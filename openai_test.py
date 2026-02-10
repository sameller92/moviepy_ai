from openai import OpenAI
my_api_key = #open AI API key

client = OpenAI(
    # defaults to os.environ.get("OPENAI_API_KEY")
    api_key=my_api_key,
)

completion = client.chat.completions.create(
  model="gpt-4-turbo-preview",
  messages=[
    # {"role": "system", "content": "You are a poetic assistant, skilled in explaining complex programming concepts with creative flair."},
    {"role": "user", "content": "Create a parody song of Gangnum Style. Return the parody song in JSON format.{\"title\": \"\",\"genre\": \"\",\"lyrics\": [{\"type\": \"\",\"content\": [\"\",\"\",\"\",\"\"]}]}\""}
  ]
)

print(completion.choices[0].message.content)
