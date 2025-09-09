timeline = res.GetProjectManager().GetCurrentProject().GetCurrentTimeline()
frame_rate = float(timeline.GetSetting("timelineFrameRate"))

track_number = 0
num_video_tracks = timeline.GetTrackCount("video")
for i in range(1, num_video_tracks + 1):
	if timeline.GetTrackName("video", i) == "yes": track_number = i
if track_number == 0: raise ValueError("Couldn't find a track named 'yes'.")

video_track_clips = timeline.GetItemListInTrack("video", track_number)
video_track_clips_sorted = sorted(video_track_clips, key=lambda clip: clip.GetSourceStartFrame())

prev_clip_end = None

for clip in video_track_clips_sorted:
	source_start_frames = clip.GetSourceStartFrame()
	source_end_frames = clip.GetSourceEndFrame()
	clip_duration_frames = clip.GetDuration()

	source_start_seconds = source_start_frames // frame_rate
	source_end_seconds = source_end_frames // frame_rate
	clip_duration_seconds = clip_duration_frames // frame_rate

	if clip_duration_seconds > 3: clip.SetClipColor('Yellow')

	if prev_clip_end is not None:
		gap_seconds = source_start_seconds - prev_clip_end
		if gap_seconds < 10: clip.SetClipColor('Purple')

	if clip_duration_seconds <= 3 and (prev_clip_end is None or gap_seconds >= 10):
		clip.SetClipColor('Blue')

	prev_clip_end = source_end_seconds