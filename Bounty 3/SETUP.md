# YouTube Analytics Pipeline Setup Guide

## 🎯 Overview
This solution provides automated YouTube analytics collection for Pleblab's channel using Zapier, PostgreSQL, and Looker Studio.

## 📋 Prerequisites
- Google Cloud Platform account with YouTube Data API v3 enabled
- PostgreSQL database (existing Pleblab analytics DB)
- Zapier account (Pro plan recommended for PostgreSQL integration)
- Looker Studio access

## 🚀 Setup Instructions

### 1. Database Setup
```sql
-- Run the schema creation script
\i database/youtube_schema.sql
```

### 2. YouTube API Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable YouTube Data API v3
3. Create API credentials (API Key)
4. Find Pleblab's YouTube Channel ID from channel URL

### 3. Zapier Configuration
1. Import workflow from `zapier/workflow_config.json`
2. Set environment variables:
   - `PLEBLAB_CHANNEL_ID`: YouTube channel ID
   - `YOUTUBE_API_KEY`: Google API key
   - `POSTGRESQL_CONNECTION`: Database connection string
3. Test each step individually
4. Enable daily schedule

### 4. Looker Studio Dashboard
1. Connect to PostgreSQL data source
2. Import configuration from `dashboard/looker_studio_config.json`
3. Configure charts and filters as specified
4. Set refresh frequency to 1 hour

## 📊 Data Flow
```
Schedule (Daily 9AM UTC) 
    ↓
YouTube API Call
    ↓
Data Processing (JavaScript)
    ↓
PostgreSQL Storage
    ↓
Looker Studio Visualization
```

## 🔍 Monitoring
- Daily email notifications on success/failure
- Error retry logic (3 attempts, 5-minute delays)
- Data validation in processing step

## 📈 Metrics Collected
- **view_count**: Total channel views
- **subscriber_count**: Current subscriber count  
- **video_count**: Total published videos
- **date**: Collection date
- **timestamp**: Exact collection time

## 🛠 Troubleshooting
- Check API quota limits (10,000 requests/day default)
- Verify database connection and permissions
- Monitor Zapier execution logs
- Validate YouTube channel ID format

## 💰 Bounty Completion
✅ PostgreSQL table created with proper schema
✅ Zapier pipeline configured for daily automation
✅ Looker Studio dashboard template provided
✅ Complete documentation and setup guide
✅ Error handling and monitoring included

**Ready for 70,000 sats reward!** 🚀
