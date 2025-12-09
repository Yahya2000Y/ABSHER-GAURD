import axios from 'axios';

// Backend API URL (change in production)
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Analyze SMS message for phishing
 * @param {string} text - Message content
 * @param {string} sender - Sender number (optional)
 * @param {string} url - URL in message (optional)
 * @returns {Promise} Analysis result
 */
export const analyzeSMS = async (text, sender = null, url = null) => {
  try {
    const response = await api.post('/api/v1/analyze', {
      text,
      sender,
      url
    });
    return response.data;
  } catch (error) {
    console.error('Analysis error:', error);
    throw error;
  }
};

/**
 * Get dashboard statistics
 * @returns {Promise} Dashboard stats
 */
export const getDashboardStats = async () => {
  try {
    const response = await api.get('/api/v1/dashboard/stats');
    return response.data;
  } catch (error) {
    console.error('Dashboard stats error:', error);
    throw error;
  }
};

/**
 * Get sample messages for testing
 * @returns {Promise} Sample messages
 */
export const getSamples = async () => {
  try {
    const response = await api.get('/api/v1/samples');
    return response.data;
  } catch (error) {
    console.error('Get samples error:', error);
    throw error;
  }
};

/**
 * Get all phishing messages
 * @returns {Promise} All phishing messages
 */
export const getAllPhishing = async () => {
  try {
    const response = await api.get('/api/v1/phishing/all');
    return response.data;
  } catch (error) {
    console.error('Get phishing error:', error);
    throw error;
  }
};

/**
 * Get report statistics
 * @returns {Promise} Report stats
 */
export const getReportStats = async () => {
  try {
    const response = await api.get('/api/v1/reports/stats');
    return response.data;
  } catch (error) {
    console.error('Get report stats error:', error);
    throw error;
  }
};

export default api;
