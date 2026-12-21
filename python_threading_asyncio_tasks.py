# import time
# import asyncio
#
# async def fetch_data(task_name):
#     print(f"Starting {task_name}...")
#     await asyncio.sleep(2)  # Simulates waiting 2 seconds for a server/camera
#     print(f"Sleeping for 2 secs {task_name}!")
#     print(f"Finished {task_name}!")
#
# async def main():
#     start = time.time()
#     # if want to run all 3 task at a time
#     await asyncio.gather(
#         fetch_data("Task 1"),
#         fetch_data("Task 2"),
#         fetch_data("Task 3")
#     )
#     print(f"Total time: {time.time() - start:.1f}s")  # Takes 6.0 seconds
#
# asyncio.run(main())


import asyncio
import time

from fontTools import __main__

'''Better Approach of Multi_Tasking_Threading'''
async def process_stream():
    while True:
        print("Reading and processing frame...")
        await asyncio.sleep(3)
        print("Frame done.")
        break

async def send_heartbeat():
    for i in range(5):
        print(f"Heartbeat {i}: Server OK")
        await asyncio.sleep(2)

async def main():
    heartbeat_task = asyncio.create_task(send_heartbeat()) ## creating a ref so it dont get garbaged after execution
    await heartbeat_task
    await process_stream()
    
    
if __name__=='__main__':
    asyncio.run(main())
    
'''That output means your two functions ran one after the other (sequentially) instead of at the same time (concurrently).
You achieved a clean exit (exit code 0 with zero warnings!), which is great—but notice the order:
1. All 5 heartbeats finished completely (0 through 4, taking 5 seconds).
2. Only after Heartbeat 4 finished did Reading and processing frame... finally start.

Why that happened

In your updated code, you likely wrote await send_heartbeat() directly inside main() (or inside start_background_logger()) instead of scheduling it with asyncio.create_task():
• await send_heartbeat(): Tells Python, "Pause main() right here and do not move to the next line until send_heartbeat() is 100% finished."
• asyncio.create_task(send_heartbeat()): Tells Python, "Start send_heartbeat() in the background right now, and immediately move on to process_stream() so they run at the same time."

How to get BOTH concurrent execution AND a clean exit (exit code 0):

Use asyncio.gather() in main()—it starts both tasks together and automatically waits for whichever one takes longer before closing:
python
async def main():
    await asyncio.gather(
        send_heartbeat(),
        process_stream(),
    )
Use code with caution.
With asyncio.gather(), you will see Reading and processing frame... and Heartbeat 0 start together at 0.0s, Frame done. print at 3.0s, Heartbeat 4 finish at 4.0s, and the script exit cleanly with exit code 0.
If you paste your updated main() function—or tell me whether you want process_stream() to keep looping while send_heartbeat() runs alongside it—I can verify your exact setup.
Try without personalization
'''
    
    
def Multi_Tasking_Threading():
    # BUG 1: Heavy/blocking function mixed directly into async
    async def process_stream():
        while True:
            print("Reading and processing frame...")
            # Simulates cv2.VideoCapture.read() or heavy YOLO/audio math
            await asyncio.sleep(3)  # <--- BLOCKS HERE! Freezes the entire program
            print("Frame done.")
            break
    
    async def send_heartbeat():
        for i in range(5):
            print(f"Heartbeat {i}: Server OK")
            await asyncio.sleep(1)
    
    # BUG 2: "Fire-and-forget" task without saving a reference (New bug in Python 3.10+)
    async def start_background_logger():
        asyncio.create_task(send_heartbeat())  # <--- Can vanish mid-run!
    
    async def main():
        await start_background_logger()
        await process_stream()
    
    # BUG 3: Deprecated pattern that started throwing errors in Python 3.10+
    loop = asyncio.get_event_loop()  # <--- DeprecationWarning / RuntimeError
    loop.run_until_complete(main())
    loop.shutdown_asyncgens()
    loop.close()