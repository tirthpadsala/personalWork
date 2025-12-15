import yt_dlp
import os
hindiSongs1 = [
     'https://www.youtube.com/watch?v=fdubeMFwuGs',
     'https://www.youtube.com/watch?v=kNlY7VKDdno',
     'https://www.youtube.com/watch?v=Q_y1rTzNY7A',
     'https://www.youtube.com/watch?v=ZhhBlQC_5N8',
     'https://www.youtube.com/watch?v=WibcvWT7KQQ',
     'https://www.youtube.com/watch?v=xWi8nDUjHGA',
     'https://www.youtube.com/watch?v=jTg15DrXhB0',
     'https://www.youtube.com/watch?v=nCD2hj6zJEc',
     'https://www.youtube.com/watch?v=oQI7lTOrbeE',
     'https://www.youtube.com/watch?v=_JND3HuOmDM',
     'https://www.youtube.com/watch?v=y12BRDS1CHI',
     'https://www.youtube.com/watch?v=uReefnBLjBA'
]



englishSongs = ['https://www.youtube.com/watch?v=31crA53Dgu0',
                'https://www.youtube.com/watch?v=ki0Ocze98U8',
                'https://www.youtube.com/watch?v=GtEvysh1654',
                'https://www.youtube.com/watch?v=08WiUcJmnZc',
                'https://www.youtube.com/watch?v=Bt6TmXqRCb4',
                'https://www.youtube.com/watch?v=yY3wc58yo2A',
                'https://www.youtube.com/watch?v=Qfm6nfz1QNQ',
                'https://www.youtube.com/watch?v=fWgboQNNfB8',
                'https://www.youtube.com/watch?v=mNEUkkoUoIA',
                'https://www.youtube.com/watch?v=OTsxpG5zsD0',
                'https://www.youtube.com/watch?v=OLGqgh8cebg']

params = '''
title ---> title of video
ext   ---> extension of video
format: best     ---> best available quality
format: 22       ---> 720p + audio
format: bestvideo+bestaudio ---> highest video/audio combined
'''

def download_youtube_video(video_url, download_path='.'):
    ydl_opts = {
        'outtmpl': f'{download_path}/%(title)s.%(ex/t)s',
        'format': '22',  # fixed
        'quiet': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

def download_audio(video_url, download_path):
    ydl_opts = {
        'format': 'bestaudio/best',
        'ffmpeg_location': r'D:\tirth\python\music\ffmpeg-7.0.2-essentials_build\bin\ffmpeg.exe',
        'outtmpl': f'{download_path}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

def with_link():
        while True:
            what2do = input('1 for audio , 2 for video , 3 for exit: ')
            
            if what2do == '1':
                url = input('Enter playable URL: ')
                
                download_audio(url, download_path=langFolder)

            elif what2do == '2':
                url = input('Enter playable URL: ')
                download_youtube_video(url)

            elif what2do == '3':
                print("Exiting")
                break

            else:
                print('bro 😑')

def with_dictionary():
    for YTlink in hindiSongs1:
                download_audio(video_url=YTlink , download_path=langFolder)

if __name__ == "__main__":
    print(params)

    lang = int(input('1 for Hindi, 2 for English: '))
    langFolder = r'music\hindi' if lang == 1 else r'music\english'
    os.makedirs(langFolder, exist_ok=True)  

    option = int(input('1 for without dictnoary , 2 for with dictionary'))

    if option==1:
            with_link()
    if option==2:
            with_dictionary()




