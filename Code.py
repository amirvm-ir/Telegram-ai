from telethon import TelegramClient, functions
import asyncio
import datetime

# اطلاعات خود را اینجا وارد کنید
api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'
your_name = "ERROR_APPS" # نام ثابت شما

client = TelegramClient('session_name', api_id, api_hash)

async def main():
    await client.start()
    print("ساعت پروفایل فعال شد...")
    
    while True:
        # دریافت زمان فعلی
        current_time = datetime.datetime.now().strftime("%H:%M")
        # تنظیم نام جدید
        new_name = f"{your_name} | {current_time} 🕒"
        
        try:
            await client(functions.account.UpdateProfileRequest(
                first_name=new_name
            ))
        except Exception as e:
            print(f"Error: {e}")
            
        # آپدیت هر ۶۰ ثانیه یکبار
        await asyncio.sleep(60)

with client:
    client.loop.run_until_complete(main())
