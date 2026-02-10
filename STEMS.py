import openai
my_api_key = #OPEN AI API KEY
from openai import OpenAI
import time
# Set your API key here
openai.api_key = my_api_key

# The name of your custom model (e.g., "STEMS")
ASSISTANT_ID = #OPENAI ASSISTANT_ID
client = OpenAI(
    # defaults to os.environ.get("OPENAI_API_KEY")
    api_key=my_api_key,
)

message = 'So when i was in 3rd or 4th grade (i don’t remember) I really didn’t want to go to one of my baseball games the next day. It was out of town and I wanted to hangout with my friends that day. I decided that I was going to fake sprain my ankle, because that’s the most plausible way (don’t know how I thought i’d be able to see my friends with an injury, but whatever). Anyways, my mom was in the living room and I fake tripped over the table. Made the waterworks come and everything. Looking back I don’t think I was too believable, but my mom decided to take me to the ER anyways. I was crying the whole way there and when we got there they rushed me in. They took X-rays and gave me an IV. All the fun stuff. Here comes the wildest part, it was actually broken. My growth plate was fractured and they immediately put me in a cast. I’ve always had a high pain tolerance, but that was actually freaky. It didn’t hurt at all. They showed us the X-ray and everything. Said I might need surgery and they needed to monitor the fracture. They had to X-ray me frequently after that to make sure my foot would still grown normally as well or something like that. I did successfully get out of that game though. I was not to happy about being in a cast and a boot for a few weeks.'

thread = client.beta.threads.create(
    messages = [
        {
            'role':'user',
            'content': message ###C CHANGE MESSAGE HERE
        }
    ]
)

run = client.beta.threads.runs.create(thread_id = thread.id, assistant_id = ASSISTANT_ID)
print(f"Run Createcd: {run.id}")

while run.status != 'completed':
    run = client.beta.threads.runs.retrieve(thread_id = thread.id, run_id = run.id)
    print(f"Run Status: {run.status}")
    time.sleep(1)
else:
    print("Run Completed!")

message_response = client.beta.threads.messages.list(thread_id=thread.id)
messages = message_response.data
latest_message = messages[0]
print(f"Response: {latest_message.content[0].text.value}")
