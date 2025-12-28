import yt_dlp
import os
# Example url of shorts
# https://youtube.com/shorts/WAYYimSiYmU?si=DX5Q7Vs0DJrkczza

FormatDict = {}
FormatList = []

try:
    def download_video(url, res, filename, WithoutAudio):
        if WithoutAudio == 1:
            ydl_opts = {
                'outtmpl': 'Videos/%(title)s.%(ext)s',   # output file name format
                'format': f'{res}',
            }
        else:
            ydl_opts = {
                'outtmpl': 'Videos/%(title)s.%(ext)s',   # output file name format
                'format': f'{res}+bestaudio/best',
            }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        

    def download_audio(url):
        ydl_opts = {
            'outtmpl': 'Videos/%(title)s.%(ext)s',   # output file name format
            'format': f'bestaudio',
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    
except Exception as e:
    print("Error in download:", e)

def list_formats(url):
    ydl_opts = {}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)  # no download
        formats = info.get('formats', [])

        # Print available formats
        for f in formats:
            print(f)
            FormatDict.update({f.get('resolution', f.get('height', '')):f['format_id']})
            FormatList.append(f.get('resolution', f.get('height', '')))
            # testFormat.append(f"{f['format_id']}")
            # resolution.append(f"{f.get('resolution', f.get('height', ''))}")
            # print(
            #     f"{f['format_id']:>5} | "
            #     f"{f['filesize']} | "
            #     f"{f.get('ext', ''):<4} | "
            #     f"{f.get('resolution', f.get('height', '')):<8} | "
            # )
        return [FormatList, FormatDict]

# list_formats("https://youtu.be/P23X_b2TEoA?si=KMMq_2LNuNtph1Td")

# download("https://youtu.be/P23X_b2TEoA?si=KMMq_2LNuNtph1Td", "4", "Doma", 0)
# data = {
#   "File Name": "PassoBenSolto",
#   "Link": "https://youtu.be/P23X_b2TEoA?si=KMMq_2LNuNtph1Td",
#   "pixel": "3"
# }

# download(data['Link'],data['pixel'],data["File Name"], 0)