import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import './styles/App.css';
import './i18n/config';
import { analyzeSMS, getDashboardStats, getSamples } from './services/api';
import Dashboard from './components/Dashboard';

function App() {
  const { t, i18n } = useTranslation();

  // State
  const [view, setView] = useState('analysis'); // 'analysis' or 'dashboard'
  const [messageText, setMessageText] = useState('');
  const [sender, setSender] = useState('');
  const [url, setUrl] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState(null);
  const [samples, setSamples] = useState(null);

  // Load samples on mount
  useEffect(() => {
    loadSamples();
  }, []);

  const loadSamples = async () => {
    try {
      const data = await getSamples();
      setSamples(data);
    } catch (error) {
      console.error('Failed to load samples:', error);
    }
  };

  // Toggle language
  const toggleLanguage = () => {
    const newLang = i18n.language === 'ar' ? 'en' : 'ar';
    i18n.changeLanguage(newLang);
    document.documentElement.setAttribute('lang', newLang);
    document.documentElement.setAttribute('dir', newLang === 'ar' ? 'rtl' : 'ltr');
  };

  // Handle analysis
  const handleAnalyze = async (e) => {
    e.preventDefault();

    if (!messageText.trim()) {
      alert(i18n.language === 'ar' ? 'الرجاء إدخال نص الرسالة' : 'Please enter message text');
      return;
    }

    setIsAnalyzing(true);
    setResult(null);

    try {
      const analysisResult = await analyzeSMS(
        messageText,
        sender || null,
        url || null
      );
      setResult(analysisResult);
    } catch (error) {
      console.error('Analysis failed:', error);
      alert(i18n.language === 'ar' ? 'فشل التحليل. حاول مرة أخرى' : 'Analysis failed. Try again');
    } finally {
      setIsAnalyzing(false);
    }
  };

  // Load sample
  const loadSample = (sample) => {
    setMessageText(sample.text_ar || sample.text_en || '');
    setSender(sample.sender || '');
    setUrl(sample.url || '');
    setResult(null);
  };

  // Clear form
  const clearForm = () => {
    setMessageText('');
    setSender('');
    setUrl('');
    setResult(null);
  };

  return (
    <div className="App" dir={i18n.language === 'ar' ? 'rtl' : 'ltr'}>
      {/* Header */}
      <header className="header">
        <button className="language-toggle" onClick={toggleLanguage}>
          {t('language_toggle')}
        </button>
        <h1>{t('app_title')}</h1>
        <p>{t('app_subtitle')}</p>
      </header>

      <div className="container">
        {/* View Toggle Buttons */}
        <div style={{ marginBottom: '20px', display: 'flex', gap: '10px', justifyContent: 'center' }}>
          <button
            className={view === 'analysis' ? 'btn btn-primary' : 'btn btn-secondary'}
            onClick={() => setView('analysis')}
          >
            {t('back_to_analysis')}
          </button>
          <button
            className={view === 'dashboard' ? 'btn btn-primary' : 'btn btn-secondary'}
            onClick={() => setView('dashboard')}
          >
            {t('view_dashboard')}
          </button>
        </div>

        {/* Analysis View */}
        {view === 'analysis' && (
          <>
            <div className="card">
              <form onSubmit={handleAnalyze}>
                {/* Message Text */}
                <div className="form-group">
                  <label className="form-label">{t('paste_sms')}</label>
                  <textarea
                    className="form-textarea"
                    value={messageText}
                    onChange={(e) => setMessageText(e.target.value)}
                    placeholder={t('paste_sms')}
                    disabled={isAnalyzing}
                  />
                </div>

                {/* Sender */}
                <div className="form-group">
                  <label className="form-label">{t('sender_optional')}</label>
                  <input
                    type="text"
                    className="form-input"
                    value={sender}
                    onChange={(e) => setSender(e.target.value)}
                    placeholder="+966501234567"
                    disabled={isAnalyzing}
                  />
                </div>

                {/* URL */}
                <div className="form-group">
                  <label className="form-label">{t('url_optional')}</label>
                  <input
                    type="text"
                    className="form-input"
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                    placeholder="https://example.com"
                    disabled={isAnalyzing}
                  />
                </div>

                {/* Buttons */}
                <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
                  <button
                    type="submit"
                    className="btn btn-primary"
                    disabled={isAnalyzing}
                    style={{ flex: 1 }}
                  >
                    {isAnalyzing ? t('analyzing') : t('analyze_button')}
                  </button>
                  <button
                    type="button"
                    className="btn btn-secondary"
                    onClick={clearForm}
                    disabled={isAnalyzing}
                  >
                    {t('clear')}
                  </button>
                </div>
              </form>

              {/* Sample Buttons */}
              {samples && (
                <div style={{ marginTop: '20px' }}>
                  <p style={{ fontWeight: 600, marginBottom: '10px' }}>{t('try_sample')}</p>
                  <div className="samples-container">
                    {samples.phishing_samples.slice(0, 2).map((sample, idx) => (
                      <button
                        key={`phishing-${idx}`}
                        className="sample-btn phishing"
                        onClick={() => loadSample(sample)}
                        disabled={isAnalyzing}
                      >
                        🚨 {t('phishing_sample')} {idx + 1}
                      </button>
                    ))}
                    {samples.legitimate_samples.slice(0, 2).map((sample, idx) => (
                      <button
                        key={`legitimate-${idx}`}
                        className="sample-btn legitimate"
                        onClick={() => loadSample(sample)}
                        disabled={isAnalyzing}
                      >
                        ✅ {t('legitimate_sample')} {idx + 1}
                      </button>
                    ))}
                  </div>
                </div>
              )}
            </div>

            {/* Results */}
            {result && (
              <div className={`result-container ${result.classification === 'legitimate' ? 'result-legitimate' : 'result-phishing'}`}>
                <h2 className={`result-title ${result.classification}`}>
                  {result.classification === 'legitimate'
                    ? t('legitimate_message')
                    : t('phishing_message')}
                </h2>

                {/* AI Confidence Breakdown */}
                {result.ai_enabled && (
                  <div className="ai-confidence-section">
                    <h3 style={{ fontSize: '1.2rem', marginBottom: '15px', fontWeight: 600 }}>
                      🤖 {i18n.language === 'ar' ? 'تحليل الذكاء الاصطناعي' : 'AI Analysis Breakdown'}
                    </h3>

                    <div className="confidence-grid">
                      {/* Overall Confidence */}
                      <div className="confidence-card overall">
                        <div className="confidence-label">
                          {i18n.language === 'ar' ? 'الثقة الإجمالية' : 'Overall Confidence'}
                        </div>
                        <div className="confidence-value">{result.confidence}%</div>
                        <div className="confidence-bar">
                          <div
                            className="confidence-fill"
                            style={{ width: `${result.confidence}%`, backgroundColor: result.classification === 'phishing' ? '#DC3545' : '#28A745' }}
                          ></div>
                        </div>
                      </div>

                      {/* AI Confidence */}
                      {result.ai_confidence !== null && (
                        <div className="confidence-card ai">
                          <div className="confidence-label">
                            {i18n.language === 'ar' ? 'نموذج الذكاء الاصطناعي (70%)' : 'AI Model (70%)'}
                          </div>
                          <div className="confidence-value">{result.ai_confidence}%</div>
                          <div className="confidence-bar">
                            <div
                              className="confidence-fill ai-fill"
                              style={{ width: `${result.ai_confidence}%` }}
                            ></div>
                          </div>
                        </div>
                      )}

                      {/* Rule Confidence */}
                      <div className="confidence-card rules">
                        <div className="confidence-label">
                          {i18n.language === 'ar' ? 'القواعد (30%)' : 'Rule-Based (30%)'}
                        </div>
                        <div className="confidence-value">{result.rule_confidence}%</div>
                        <div className="confidence-bar">
                          <div
                            className="confidence-fill rules-fill"
                            style={{ width: `${result.rule_confidence}%` }}
                          ></div>
                        </div>
                      </div>
                    </div>

                    {/* Model Information */}
                    {result.ai_method && (
                      <div className="model-info">
                        <div style={{ fontSize: '0.9rem', color: '#6C757D' }}>
                          <strong>{i18n.language === 'ar' ? 'النموذج:' : 'AI Model:'}</strong> {result.ai_method}
                        </div>
                      </div>
                    )}
                  </div>
                )}

                {/* Explainable AI - Top Triggers */}
                {result.explanation && result.explanation.top_triggers && result.explanation.top_triggers.length > 0 && (
                  <div className="explainable-ai-section">
                    <h3 style={{ fontSize: '1.2rem', marginBottom: '15px', fontWeight: 600 }}>
                      💡 {i18n.language === 'ar' ? 'لماذا هذا التصنيف؟' : 'Why This Classification?'}
                    </h3>

                    {/* Summary */}
                    <div className="explanation-summary">
                      <p style={{ fontSize: '1rem', lineHeight: '1.6' }}>
                        {i18n.language === 'ar'
                          ? result.explanation.summary.ar
                          : result.explanation.summary.en}
                      </p>
                    </div>

                    {/* Top 5 Triggers */}
                    <div className="triggers-list">
                      <h4 style={{ fontSize: '1rem', marginBottom: '12px', color: '#495057' }}>
                        {i18n.language === 'ar' ? 'أهم إشارات الكشف:' : 'Top Detection Signals:'}
                      </h4>
                      {result.explanation.top_triggers.slice(0, 5).map((trigger, idx) => (
                        <div key={idx} className="trigger-item">
                          <div className="trigger-rank">{idx + 1}</div>
                          <div className="trigger-content">
                            <div className="trigger-type">
                              {trigger.type === 'url_present' && '🔗'}
                              {trigger.type === 'phone_number' && '📱'}
                              {trigger.type === 'contact_request' && '☎️'}
                              {trigger.type === 'urgency' && '⚡'}
                              {trigger.type === 'fear' && '⚠️'}
                              {trigger.type === 'keyword' && '🔤'}
                              {' '}
                              {i18n.language === 'ar'
                                ? trigger.description_ar || trigger.description_en
                                : trigger.description_en}
                            </div>
                            {trigger.value && trigger.type === 'keyword' && (
                              <div className="trigger-value">"{trigger.value}"</div>
                            )}
                          </div>
                          <div className="trigger-weight">
                            {(trigger.weight * 100).toFixed(1)}%
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Performance Metrics */}
                {result.performance && (
                  <div className="performance-section">
                    <h3 style={{ fontSize: '1.2rem', marginBottom: '15px', fontWeight: 600 }}>
                      ⚡ {i18n.language === 'ar' ? 'مقاييس الأداء' : 'Performance Metrics'}
                    </h3>

                    <div className="performance-grid">
                      <div className="performance-metric">
                        <div className="metric-label">
                          {i18n.language === 'ar' ? 'وقت الاستجابة' : 'Total Response Time'}
                        </div>
                        <div className="metric-value">
                          {result.performance.total_time_ms.toFixed(2)} ms
                        </div>
                        <div className={`metric-status ${result.performance.total_time_ms < 200 ? 'status-good' : 'status-warning'}`}>
                          {result.performance.total_time_ms < 200
                            ? (i18n.language === 'ar' ? '✓ جاهز للإنتاج' : '✓ Production Ready')
                            : (i18n.language === 'ar' ? '⚠ يحتاج تحسين' : '⚠ Optimization Needed')}
                        </div>
                      </div>

                      {result.performance.ai_time_ms && (
                        <div className="performance-metric">
                          <div className="metric-label">
                            {i18n.language === 'ar' ? 'معالجة الذكاء الاصطناعي' : 'AI Processing'}
                          </div>
                          <div className="metric-value">
                            {result.performance.ai_time_ms.toFixed(2)} ms
                          </div>
                        </div>
                      )}

                      <div className="performance-metric">
                        <div className="metric-label">
                          {i18n.language === 'ar' ? 'معالجة القواعد' : 'Rules Processing'}
                        </div>
                        <div className="metric-value">
                          {result.performance.rules_time_ms.toFixed(2)} ms
                        </div>
                      </div>

                      <div className="performance-metric">
                        <div className="metric-label">
                          {i18n.language === 'ar' ? 'طول الرسالة' : 'Message Length'}
                        </div>
                        <div className="metric-value">
                          {result.performance.message_length} chars
                        </div>
                      </div>
                    </div>
                  </div>
                )}

                {/* Basic Info */}
                <div className="result-info">
                  {result.sender && (
                    <p><strong>{t('sender')}:</strong> {result.sender}</p>
                  )}
                  {result.extracted_url && (
                    <p><strong>{t('link')}:</strong> <code>{result.extracted_url}</code></p>
                  )}
                </div>

                {/* Recommendation */}
                <div className="recommendation">
                  <strong>{t('recommendation')}:</strong>
                  <p>{result.recommendation}</p>
                </div>

                {/* Auto-Report (if phishing) */}
                {result.report && result.report.submitted && (
                  <div className="auto-report">
                    <h3>📋 {t('auto_report_title')}</h3>
                    <p>{i18n.language === 'ar' ? result.report.confirmation_ar : result.report.confirmation_en}</p>
                  </div>
                )}

                {/* Model Version Badge */}
                <div style={{ marginTop: '20px', padding: '10px', background: '#F8F9FA', borderRadius: '8px', textAlign: 'center' }}>
                  <div style={{ fontSize: '0.85rem', color: '#6C757D' }}>
                    {i18n.language === 'ar'
                      ? '🏆 مسار الذكاء الاصطناعي والأمن | Absher Guard v2.0 | النموذج: Random Forest + Logistic Regression'
                      : '🏆 AI & Security Prediction Track | Absher Guard v2.0 | Model: Random Forest + Logistic Regression Ensemble'}
                  </div>
                </div>
              </div>
            )}
          </>
        )}

        {/* Dashboard View */}
        {view === 'dashboard' && <Dashboard />}
      </div>

      {/* Footer */}
      <footer style={{ textAlign: 'center', padding: '40px 20px', color: '#6C757D' }}>
        <p>© 2024 Absher Guard | حارس أبشر</p>
        <p style={{ fontSize: '0.9rem', marginTop: '10px' }}>
          {i18n.language === 'ar'
            ? 'نظام تجريبي لأغراض العرض - هاكاثون أبشر طويق'
            : 'Demo System for Demonstration - Absher Tuwaiq Hackathon'}
        </p>
      </footer>
    </div>
  );
}

export default App;
