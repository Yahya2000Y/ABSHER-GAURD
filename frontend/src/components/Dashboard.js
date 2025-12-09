import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { getDashboardStats } from '../services/api';

function Dashboard() {
  const { t } = useTranslation();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadStats();
    // Refresh every 30 seconds
    const interval = setInterval(loadStats, 30000);
    return () => clearInterval(interval);
  }, []);

  const loadStats = async () => {
    try {
      setLoading(true);
      const data = await getDashboardStats();
      setStats(data);
      setError(null);
    } catch (err) {
      console.error('Failed to load stats:', err);
      setError('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (loading && !stats) {
    return (
      <div className="loading">
        <div className="loading-spinner"></div>
        <p>{t('analyzing')}</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="card" style={{ textAlign: 'center', padding: '40px' }}>
        <p style={{ color: '#DC3545' }}>❌ {error}</p>
        <button className="btn btn-primary" onClick={loadStats} style={{ marginTop: '20px' }}>
          Retry
        </button>
      </div>
    );
  }

  if (!stats) {
    return null;
  }

  return (
    <div>
      <h2 style={{ marginBottom: '30px', fontSize: '2rem', fontWeight: 700 }}>
        {t('dashboard_title')}
      </h2>

      {/* Statistics Cards */}
      <div className="dashboard-grid">
        {/* Total Analyzed */}
        <div className="stat-card">
          <div style={{ fontSize: '3rem' }}>📊</div>
          <div className="stat-value">{stats.total_analyzed}</div>
          <div className="stat-label">{t('total_analyzed')}</div>
        </div>

        {/* Phishing Detected */}
        <div className="stat-card">
          <div style={{ fontSize: '3rem' }}>🚨</div>
          <div className="stat-value" style={{ color: '#DC3545' }}>
            {stats.phishing_detected}
          </div>
          <div className="stat-label">{t('phishing_detected')}</div>
        </div>

        {/* Legitimate Messages */}
        <div className="stat-card">
          <div style={{ fontSize: '3rem' }}>✅</div>
          <div className="stat-value" style={{ color: '#28A745' }}>
            {stats.legitimate_messages}
          </div>
          <div className="stat-label">{t('legitimate_messages')}</div>
        </div>

        {/* Reports Submitted */}
        <div className="stat-card">
          <div style={{ fontSize: '3rem' }}>📋</div>
          <div className="stat-value" style={{ color: '#FFD700' }}>
            {stats.reports_submitted}
          </div>
          <div className="stat-label">{t('reports_submitted')}</div>
        </div>
      </div>

      {/* Detection Rate */}
      <div className="card">
        <h3 style={{ marginBottom: '15px', fontSize: '1.5rem' }}>
          {t('detection_rate')}
        </h3>
        <div style={{ display: 'flex', alignItems: 'center', gap: '20px' }}>
          <div
            style={{
              fontSize: '3rem',
              fontWeight: 700,
              color: '#006C35'
            }}
          >
            {stats.detection_rate}%
          </div>
          <div style={{ flex: 1, background: '#F8F9FA', borderRadius: '10px', height: '30px', overflow: 'hidden' }}>
            <div
              style={{
                background: 'linear-gradient(90deg, #006C35, #28A745)',
                height: '100%',
                width: `${stats.detection_rate}%`,
                transition: 'width 0.5s ease'
              }}
            ></div>
          </div>
        </div>
      </div>

      {/* Top Malicious Domains */}
      <div className="card">
        <h3 style={{ marginBottom: '20px', fontSize: '1.5rem' }}>
          🌐 {t('top_malicious_domains')}
        </h3>

        {stats.top_malicious_domains.length === 0 ? (
          <p style={{ color: '#6C757D', textAlign: 'center', padding: '20px' }}>
            {t('language_toggle') === 'العربية' ? 'No malicious domains detected yet' : 'لم يتم اكتشاف نطاقات خبيثة بعد'}
          </p>
        ) : (
          <ul className="domain-list">
            {stats.top_malicious_domains.map((domain, idx) => (
              <li key={idx} className="domain-item">
                <span className="domain-name">{domain.domain}</span>
                <span className="domain-count">{domain.count}</span>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Recent Threats */}
      <div className="card">
        <h3 style={{ marginBottom: '20px', fontSize: '1.5rem' }}>
          ⚠️ {t('recent_threats')}
        </h3>

        {stats.recent_threats.length === 0 ? (
          <p style={{ color: '#6C757D', textAlign: 'center', padding: '20px' }}>
            {t('language_toggle') === 'العربية' ? 'No threats detected yet' : 'لم يتم اكتشاف تهديدات بعد'}
          </p>
        ) : (
          <ul className="threat-list">
            {stats.recent_threats.map((threat) => (
              <li key={threat.id} className="threat-item">
                <div className="threat-message">{threat.message_preview}</div>
                <div className="threat-meta">
                  {threat.sender && <span>📱 {threat.sender} • </span>}
                  {threat.link && <span>🔗 {threat.link} • </span>}
                  <span>🕒 {new Date(threat.detected_at).toLocaleString()}</span>
                  {threat.report_submitted && (
                    <span style={{ marginLeft: '10px', color: '#28A745', fontWeight: 600 }}>
                      ✓ {t('language_toggle') === 'العربية' ? 'Reported' : 'تم الإبلاغ'}
                    </span>
                  )}
                </div>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Refresh Button */}
      <div style={{ textAlign: 'center', marginTop: '30px' }}>
        <button className="btn btn-secondary" onClick={loadStats}>
          🔄 {t('language_toggle') === 'العربية' ? 'Refresh Data' : 'تحديث البيانات'}
        </button>
      </div>
    </div>
  );
}

export default Dashboard;
