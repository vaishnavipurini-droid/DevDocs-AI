
import axios from "axios";

const API_URL = import.meta.env.VITE_API_BASE_URL;

export const ingestWebsite = async (url) => {
  const response = await axios.post(
    `${API_URL}/ingest-website`,
    null,
    {
      params: { url }
    }
  );

  return response.data;
};
