import asyncio
import schedule
import time
from telegram import Bot

TOKEN = "8854809707:AAEoHXu1oXEWXpYqnynb_UDGT3TAK25-t2c"
CHAT_ID = "641567337"

bot = Bot(token=TOKEN)

# 1. 원하는 메시지들을 각각 만들어 줍니다.
async def send_attendance_1():
    await bot.send_message(chat_id=CHAT_ID, text="🔔 [사전 출결] 예배 사전 출결 취합을 올려주세요!")

async def send_attendance_2():
    await bot.send_message(chat_id=CHAT_ID, text="🔔 [예배 출결] 예배 출결 취합을 올려주세요!")

async def send_task_reminder():
    await bot.send_message(chat_id=CHAT_ID, text="🔔 [가정 예배] 가정 예배 취합 해주세요!")

# asyncio 실행용 함수
def run_task(task_func):
    asyncio.run(task_func())

# 2. 요일과 시간, 실행할 메시지를 각각 등록합니다.
schedule.every().tuesday.at("20:00").do(run_task, send_attendance_1)
schedule.every().tuesday.at("20:00").do(run_task, send_attendance_1)

schedule.every().wednesday.at("22:00").do(run_task, send_attendance_2)
schedule.every().sunday.at("22:00").do(run_task, send_attendance_2)

schedule.every().sunday.at("18:00").do(run_task, send_task_reminder)


print("여러 개의 알림 봇이 정상적으로 실행 중입니다...")

while True:
    schedule.run_pending()
    time.sleep(1)