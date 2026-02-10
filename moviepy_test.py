from moviepy.editor import *
from moviepy.video.io.VideoFileClip import VideoFileClip
import os

desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop') 

# Replace these with your intro and outro video file paths
intro_video_path = desktop+'/intro.mp4'
outro_video_path = desktop+'/outro.mp4'

# Replace this with the path to your text document
text_document_path = desktop + '/text.txt'

# Load the intro and outro video clips
intro_clip = VideoFileClip(intro_video_path)
outro_clip = VideoFileClip(outro_video_path)



def combineVideo():
    # List of video files to concatenate
    video_files = [desktop+"/intro.mp4", desktop+"/outro.mp4"]
    # Load video clips
    video_clips = [VideoFileClip(video_file) for video_file in video_files]
    # Concatenate video clips and the text clip
    final_video = clips_array([[clip] for clip in video_clips])
    # Set the output video file path
    output_path = desktop+"/combine_video.mp4"
    # Write the final concatenated video to the output file
    final_video.write_videofile(output_path, codec='libx264')
    # # Close video clips
    # for clip in video_clips:
    #     clip.close()

    print(f"Concatenated video saved to {output_path}")

def concatVideo():
    # List of video files to concatenate
    video_files = [desktop+"/intro.mp4", desktop+"/outro.mp4"]
    # Load video clips
    video_clips = [VideoFileClip(video_file) for video_file in video_files]
    # Concatenate video clips
    final_video = concatenate_videoclips(video_clips, method="compose")
    # Set the output video file path
    output_path = desktop+"/concat_video.mp4"
    # Write the final concatenated video to the output file
    final_video.write_videofile(output_path, codec='libx264')

concatVideo()
# combineVideo()