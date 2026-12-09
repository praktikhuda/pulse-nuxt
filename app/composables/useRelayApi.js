import axios from 'axios';

export const useRelayApi = () => {
  const config = useRuntimeConfig();
  const baseURL = config.public.relayApiBase || 'https://ai.praktik.web.id';

  const client = axios.create({
    baseURL,
    headers: {
      'Content-Type': 'application/json',
      Accept: 'application/json',
    },
    timeout: 10000,
  });

  const getOverview = async () => {
    const res = await client.get('/api/stats/overview');
    return res.data;
  };

  const getUsage = async (hours = 24) => {
    const res = await client.get(`/api/stats/usage?hours=${hours}`);
    return res.data;
  };

  const getRecentLogs = async (limit = 50) => {
    const res = await client.get(`/api/stats/recent?limit=${limit}`);
    return res.data;
  };

  const getQuota = async () => {
    const res = await client.get('/api/quota');
    return res.data;
  };

  const toggleAccount = async (accountId, isActive) => {
    const res = await client.post('/api/accounts/toggle', {
      account_id: accountId,
      is_active: isActive,
    });
    return res.data;
  };

  const getModels = async (scope = '') => {
    const endpoint = scope ? `/${scope}/v1/models` : '/v1/models';
    const res = await client.get(endpoint);
    return res.data;
  };

  return {
    client,
    getOverview,
    getUsage,
    getRecentLogs,
    getQuota,
    toggleAccount,
    getModels,
  };
};
