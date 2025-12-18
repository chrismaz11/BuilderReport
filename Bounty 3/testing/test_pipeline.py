#!/usr/bin/env python3
"""
YouTube Analytics Pipeline Testing Script
Validates the complete data flow from API to database
"""

import requests
import psycopg2
import json
from datetime import datetime
import os

class YouTubePipelineTester:
    def __init__(self):
        self.api_key = os.getenv('YOUTUBE_API_KEY', 'YOUR_API_KEY')
        self.channel_id = os.getenv('PLEBLAB_CHANNEL_ID', 'UC_CHANNEL_ID')
        self.db_connection = os.getenv('POSTGRESQL_CONNECTION', 'postgresql://localhost/analytics')
        
    def test_youtube_api(self):
        """Test YouTube API connectivity and data format"""
        print("🔍 Testing YouTube API...")
        
        url = "https://www.googleapis.com/youtube/v3/channels"
        params = {
            'part': 'statistics',
            'id': self.channel_id,
            'key': self.api_key
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            if 'items' not in data or len(data['items']) == 0:
                raise Exception("No channel data found")
                
            stats = data['items'][0]['statistics']
            required_fields = ['viewCount', 'subscriberCount', 'videoCount']
            
            for field in required_fields:
                if field not in stats:
                    raise Exception(f"Missing required field: {field}")
                    
            print("✅ YouTube API test passed")
            return {
                'view_count': int(stats['viewCount']),
                'subscriber_count': int(stats['subscriberCount']),
                'video_count': int(stats['videoCount'])
            }
            
        except Exception as e:
            print(f"❌ YouTube API test failed: {e}")
            return None
    
    def test_database_connection(self):
        """Test PostgreSQL database connectivity"""
        print("🔍 Testing database connection...")
        
        try:
            conn = psycopg2.connect(self.db_connection)
            cursor = conn.cursor()
            
            # Test table exists
            cursor.execute("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = 'youtube_pleblab'
                );
            """)
            
            table_exists = cursor.fetchone()[0]
            if not table_exists:
                raise Exception("youtube_pleblab table does not exist")
                
            print("✅ Database connection test passed")
            return conn
            
        except Exception as e:
            print(f"❌ Database test failed: {e}")
            return None
    
    def test_data_insertion(self, youtube_data, conn):
        """Test data insertion into database"""
        print("🔍 Testing data insertion...")
        
        try:
            cursor = conn.cursor()
            
            # Insert test data
            cursor.execute("""
                INSERT INTO youtube_pleblab (date, view_count, subscriber_count, video_count)
                VALUES (CURRENT_DATE, %s, %s, %s)
                ON CONFLICT (date) 
                DO UPDATE SET 
                    view_count = EXCLUDED.view_count,
                    subscriber_count = EXCLUDED.subscriber_count,
                    video_count = EXCLUDED.video_count,
                    timestamp = NOW()
                RETURNING *;
            """, (youtube_data['view_count'], youtube_data['subscriber_count'], youtube_data['video_count']))
            
            result = cursor.fetchone()
            conn.commit()
            
            if result:
                print("✅ Data insertion test passed")
                print(f"   Inserted: Views={result[3]}, Subscribers={result[4]}, Videos={result[5]}")
                return True
            else:
                raise Exception("No data returned from insert")
                
        except Exception as e:
            print(f"❌ Data insertion test failed: {e}")
            conn.rollback()
            return False
    
    def test_dashboard_query(self, conn):
        """Test queries that will be used in Looker Studio"""
        print("🔍 Testing dashboard queries...")
        
        try:
            cursor = conn.cursor()
            
            # Test latest metrics view
            cursor.execute("SELECT * FROM youtube_latest_metrics LIMIT 5;")
            results = cursor.fetchall()
            
            if len(results) > 0:
                print("✅ Dashboard query test passed")
                print(f"   Found {len(results)} recent records")
                return True
            else:
                print("⚠️  No data found for dashboard queries")
                return False
                
        except Exception as e:
            print(f"❌ Dashboard query test failed: {e}")
            return False
    
    def run_full_test(self):
        """Run complete pipeline test"""
        print("🚀 Starting YouTube Analytics Pipeline Test")
        print("=" * 50)
        
        # Test YouTube API
        youtube_data = self.test_youtube_api()
        if not youtube_data:
            return False
            
        # Test database
        conn = self.test_database_connection()
        if not conn:
            return False
            
        # Test data insertion
        if not self.test_data_insertion(youtube_data, conn):
            return False
            
        # Test dashboard queries
        if not self.test_dashboard_query(conn):
            return False
            
        conn.close()
        
        print("=" * 50)
        print("🎉 All tests passed! Pipeline is ready for production.")
        return True

if __name__ == "__main__":
    tester = YouTubePipelineTester()
    success = tester.run_full_test()
    exit(0 if success else 1)
