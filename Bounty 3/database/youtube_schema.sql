-- YouTube Analytics Table Schema for Pleblab
-- This table stores daily YouTube channel statistics

CREATE TABLE IF NOT EXISTS youtube_pleblab (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    timestamp TIMESTAMPTZ DEFAULT NOW(),
    view_count BIGINT NOT NULL,
    subscriber_count BIGINT NOT NULL,
    video_count BIGINT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    
    -- Ensure one record per date
    UNIQUE(date)
);

-- Create index for efficient date-based queries
CREATE INDEX IF NOT EXISTS idx_youtube_pleblab_date ON youtube_pleblab(date);
CREATE INDEX IF NOT EXISTS idx_youtube_pleblab_timestamp ON youtube_pleblab(timestamp);

-- Insert sample data for testing
INSERT INTO youtube_pleblab (date, view_count, subscriber_count, video_count) 
VALUES 
    (CURRENT_DATE - INTERVAL '7 days', 150000, 2500, 45),
    (CURRENT_DATE - INTERVAL '6 days', 152000, 2520, 45),
    (CURRENT_DATE - INTERVAL '5 days', 154000, 2540, 46),
    (CURRENT_DATE - INTERVAL '4 days', 156000, 2560, 46),
    (CURRENT_DATE - INTERVAL '3 days', 158000, 2580, 47),
    (CURRENT_DATE - INTERVAL '2 days', 160000, 2600, 47),
    (CURRENT_DATE - INTERVAL '1 day', 162000, 2620, 48)
ON CONFLICT (date) DO NOTHING;

-- View to get latest metrics
CREATE OR REPLACE VIEW youtube_latest_metrics AS
SELECT 
    date,
    view_count,
    subscriber_count,
    video_count,
    (view_count - LAG(view_count) OVER (ORDER BY date)) AS daily_view_growth,
    (subscriber_count - LAG(subscriber_count) OVER (ORDER BY date)) AS daily_subscriber_growth
FROM youtube_pleblab
ORDER BY date DESC
LIMIT 30;
