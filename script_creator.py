import openai
import json
from openai import OpenAI

my_api_key = #OPEN AI API KEY

client = OpenAI(
    # defaults to os.environ.get("OPENAI_API_KEY")
    api_key=my_api_key,
)

def generate_video_idea(prompt, max_tokens=150):
    """
    Generates a video idea based on a prompt.
    :param prompt: A string prompt to guide the AI.
    :param max_tokens: The maximum number of tokens to generate.
    :return: A string containing the generated idea.
    """
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo-1106",
        messages=[
            # {"role": "system", "content": "You are a poetic assistant, skilled in explaining complex programming concepts with creative flair."},
            {"role": "user", "content": prompt}
        ]
    )

    idea = completion.choices[0].message.content
    return idea

# Example prompts you could use
video_idea_prompt = "I need a unique and engaging idea for a YouTube video in the technology niche. The video should be educational yet captivating for a wide range of audiences."

script_prompt = "Write a script for an engaging and informative YouTube video about the latest trends in renewable energy for a general audience. Start with a greeting, an introduction to the topic, three main discussion points, and a conclusion."

# Generate a video idea
# video_idea = generate_video_idea(video_idea_prompt)
# print("Video Idea:")
# print(video_idea)

# # Generate a script based on the video idea
# video_script = generate_video_idea(script_prompt)

# print("\nVideo Script:")
# print(video_script)

#JSON Mode
def generateJSON(prompt):
    completion = client.chat.completions.create(
        extra_headers={ "type": "json_object" },
        model="gpt-3.5-turbo-1106",
        messages=[
            # {"role": "system", "content": "You are a poetic assistant, skilled in explaining complex programming concepts with creative flair."},
            {"role": "user", "content": prompt}
        ]
    )
    idea = completion.choices[0].message.content
    return idea

def json_to_escaped_string(data):
    # Convert the Python dictionary to a JSON string
    json_string = json.dumps(data)
    # Escape double quotes in the JSON string
    escaped_string = json_string.replace('"', '\\"')
    return escaped_string

def remove_newlines(input_string):
    try:
        input_string.replace('\n', '')
        input_string.replace('  ', '')
    except:
        print("error")
    return input_string

template = {
    "video_script": {
        "title": "{{Video Title}}",
        "hook": "{{Catchy opening to grab attention}}",
        "introduction": {
            "greeting": "{{Greeting phrase}}",
            "topic_introduction": "{{Brief introduction of the topic}}",
            "video_purpose": "{{Purpose of the video}}"
        },
        "body": [
            {
            "section": "1",
            "heading": "{{Heading of section 1}}",
            "content": "{{Content of section 1}}",
            "content_details": [
                {
                "content": {
                    "visuals": "{{Description of video visuals for content_1}}",
                    "duration": "{{Duration of content_1 visuals}}",
                    "theme": "{{Theme of content_1}}",
                    "tone": "{{Tone of content_1}}",
                    "transition": {
                    "description": "{{How content_1 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                },
                {
                "content": {
                    "visuals": "{{Description of video visuals for content_2}}",
                    "duration": "{{Duration of content_2 visuals}}",
                    "theme": "{{Theme of content_2}}",
                    "tone": "{{Tone of content_2}}",
                    "transition": {
                    "description": "{{How content_2 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                }
            ]
            },
            {
            "section": "2",
            "heading": "{{Heading of section 2}}",
            "content": "{{Content of section 2}}",
            "content_details": [
                {
                "content_1": {
                    "visuals": "{{Description of visuals for content_1}}",
                    "duration": "{{Duration of content_1 visuals}}",
                    "theme": "{{Theme of content_1}}",
                    "tone": "{{Tone of content_1}}",
                    "transition": {
                    "description": "{{How content_1 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                },
                {
                "content_2": {
                    "visuals": "{{Description of visuals for content_2}}",
                    "duration": "{{Duration of content_2 visuals}}",
                    "theme": "{{Theme of content_2}}",
                    "tone": "{{Tone of content_2}}",
                    "transition": {
                    "description": "{{How content_2 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                }
            ]
            },
            {
            "section": "3",
            "heading": "{{Heading of section 3}}",
            "content": "{{Content of section 3}}",
            "content_details": [
                {
                "content_1": {
                    "visuals": "{{Description of visuals for content_1}}",
                    "duration": "{{Duration of content_1 visuals}}",
                    "theme": "{{Theme of content_1}}",
                    "tone": "{{Tone of content_1}}",
                    "transition": {
                    "description": "{{How content_1 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                },
                {
                "content_2": {
                    "visuals": "{{Description of visuals for content_2}}",
                    "duration": "{{Duration of content_2 visuals}}",
                    "theme": "{{Theme of content_2}}",
                    "tone": "{{Tone of content_2}}",
                    "transition": {
                    "description": "{{How content_2 transitions to the next}}",
                    "effect": "{{Transition effect, if any}}"
                    }
                }
                }
            ]
            }
        ],
        "conclusion": {
            "summary": "{{Summary of key points}}",
            "closing_statement": "{{Closing statement}}"
        },
        "call_to_action": {
            "like_and_subscribe": "{{Prompt to like and subscribe}}",
            "social_media": "{{Social media handles to follow}}",
            "additional_links": "{{Any additional links or call to actions}}"
        },
        "metadata": {
            "tags": ["{{Tag1}}", "{{Tag2}}", "{{Tag3}}", "..."],
            "description": "{{Video description for YouTube SEO}}",
            "thumbnail": "{{Thumbnail image URL or path}}"
        }
    }
}

simpletemplate = {
    "video_script": {
        "title": "{{Video Title}}",
        "hook": "{{Catchy opening to grab attention}}",
        "introduction": {
            "greeting": "{{Greeting phrase}}",
            "topic_introduction": "{{Brief introduction of the topic}}",
            "video_purpose": "{{Purpose of the video}}"
        },
        "body": [
            {
            "section": "1",
            "heading": "{{Heading of section 1}}",
            "content": "{{Content of section 1}}"
            },
            {
            "section": "2",
            "heading": "{{Heading of section 2}}",
            "content": "{{Content of section 2}}"
            },
            {
            "section": "3",
            "heading": "{{Heading of section 3}}",
            "content": "{{Content of section 3}}"
            }
        ],
        "conclusion": {
            "summary": "{{Summary of key points}}",
            "closing_statement": "{{Closing statement}}"
        },
        "call_to_action": {
            "like_and_subscribe": "{{Prompt to like and subscribe}}",
            "social_media": "{{Social media handles to follow}}",
            "additional_links": "{{Any additional links or call to actions}}"
        },
        "metadata": {
            "tags": ["{{Tag1}}", "{{Tag2}}", "{{Tag3}}", "..."],
            "description": "{{Video description for YouTube SEO}}",
            "thumbnail": "{{Thumbnail image URL or path}}"
        }
    }
}

prompt_custom = "a youtube video about Studio Ghibli movie tier list with rankings S to F."
prompt_extra = "using this JSON format, but do not limit the 'body' to just three 'segments'. Use as many segments as needed to tell a story. Do not engage the audience."
prompt = prompt_custom + prompt_extra + json_to_escaped_string(simpletemplate)

cleaned_string = remove_newlines(generateJSON(prompt))
print(cleaned_string)  # "This is a string.It has a newline."
