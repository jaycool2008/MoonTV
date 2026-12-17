import sys, io

src, dst = sys.argv[1], sys.argv[2]
KEEP = ('央视频道', '卫视频道', '体育频道', '电影频道', '动画频道', '港·澳·台')

out = ['#EXTM3U x-tvg-url="https://live.fanmingming.com/e.xml"']
cur = None
count = 0
with io.open(src, encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line.startswith('#EXTINF'):
            cur = None
            for g in KEEP:
                if g in line:
                    cur = line
                    break
        elif cur and line.startswith(('http://', 'https://')):
            out.append(cur)
            out.append(line)
            count += 1
            cur = None

with io.open(dst, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('kept streams: %d' % count)