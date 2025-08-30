import os
import sys
from datetime import datetime, timedelta
from prefect import flow, task
from prefect.schedules import CronSchedule
import subprocess

# Add the scripts directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

@task
def run_ingestion():
    """Run the data ingestion script"""
    try:
        # Run the ingestion script
        result = subprocess.run([
            sys.executable, 
            os.path.join(os.path.dirname(__file__), "ingestion.py")
        ], capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
        
        if result.returncode == 0:
            print("✅ Ingestion completed successfully")
            print(result.stdout)
            return True
        else:
            print("❌ Ingestion failed")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error running ingestion: {e}")
        return False

@task
def backup_raw_data():
    """Create timestamped backup of raw data"""
    try:
        from datetime import datetime
        import shutil
        
        # Create backup directory with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = f"data/raw/backup_{timestamp}"
        
        # Create backup directory
        os.makedirs(backup_dir, exist_ok=True)
        
        # Copy raw CSV files to backup
        raw_files = ["orders_raw.csv", "customers_raw.csv", "products_raw.csv"]
        for file in raw_files:
            src = f"data/raw/{file}"
            dst = f"{backup_dir}/{file}"
            if os.path.exists(src):
                shutil.copy2(src, dst)
        
        print(f"✅ Raw data backed up to {backup_dir}")
        return True
    except Exception as e:
        print(f"❌ Error backing up raw data: {e}")
        return False

@flow(name="E-commerce Data Pipeline")
def ecommerce_pipeline():
    """Main pipeline flow that orchestrates data ingestion and backup"""
    print(f"🚀 Starting E-commerce Data Pipeline at {datetime.now()}")
    
    # Backup existing raw data
    backup_success = backup_raw_data()
    
    # Run ingestion
    ingestion_success = run_ingestion()
    
    if ingestion_success:
        print("✅ Pipeline completed successfully")
    else:
        print("❌ Pipeline failed")
    
    return ingestion_success

# Schedule the pipeline to run every hour
@flow(name="Scheduled E-commerce Pipeline")
def scheduled_pipeline():
    """Scheduled version of the pipeline"""
    return ecommerce_pipeline()

if __name__ == "__main__":
    # Run the pipeline immediately
    ecommerce_pipeline()
