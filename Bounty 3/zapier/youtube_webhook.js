/**
 * Zapier Webhook Handler for YouTube Analytics
 * This script processes YouTube API data and formats it for database insertion
 */

// Main function to process YouTube API response
function processYouTubeData(inputData) {
    // Extract statistics from YouTube API response
    const statistics = inputData.items[0].statistics;
    
    // Format data for database insertion
    const formattedData = {
        date: new Date().toISOString().split('T')[0], // YYYY-MM-DD format
        timestamp: new Date().toISOString(),
        view_count: parseInt(statistics.viewCount),
        subscriber_count: parseInt(statistics.subscriberCount),
        video_count: parseInt(statistics.videoCount)
    };
    
    // Validate data
    if (!formattedData.view_count || !formattedData.subscriber_count || !formattedData.video_count) {
        throw new Error('Invalid YouTube API response: missing required statistics');
    }
    
    return formattedData;
}

// SQL query template for upserting data
const SQL_UPSERT_QUERY = `
INSERT INTO youtube_pleblab (date, view_count, subscriber_count, video_count)
VALUES ($1, $2, $3, $4)
ON CONFLICT (date) 
DO UPDATE SET 
    view_count = EXCLUDED.view_count,
    subscriber_count = EXCLUDED.subscriber_count,
    video_count = EXCLUDED.video_count,
    timestamp = NOW()
RETURNING *;
`;

// Zapier Code Step Implementation
const output = [];

try {
    // Process the YouTube API response
    const processedData = processYouTubeData(inputData);
    
    // Format for database insertion
    output.push({
        sql_query: SQL_UPSERT_QUERY,
        parameters: [
            processedData.date,
            processedData.view_count,
            processedData.subscriber_count,
            processedData.video_count
        ],
        formatted_data: processedData,
        success: true,
        message: `Processed YouTube data for ${processedData.date}`
    });
    
} catch (error) {
    output.push({
        success: false,
        error: error.message,
        timestamp: new Date().toISOString()
    });
}

return output;
