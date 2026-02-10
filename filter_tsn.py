#!/usr/bin/env python3
"""Filter IPTV playlist for TSN channels"""

def filter_tsn_channels(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    filtered = ['#EXTM3U\n']
    i = 0
    channel_count = 0

    while i < len(lines):
        line = lines[i].strip()

        # Look for TSN channels (TSN1, TSN2, TSN3, TSN4, TSN5)
        if line.startswith('#EXTINF') and 'TSN' in line and '.ca@' in line:
            # Add the EXTINF line
            filtered.append(lines[i])
            # Add the URL line (next line)
            if i + 1 < len(lines):
                filtered.append(lines[i + 1])
                channel_count += 1
            i += 2
            continue
        i += 1

    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(filtered)

    print(f"✓ Filtered {channel_count} TSN channels to {output_file}")
    return channel_count

if __name__ == '__main__':
    count = filter_tsn_channels('iptv-full.m3u', 'tsn-playlist.m3u')
    print(f"\nChannels extracted:")
    with open('tsn-playlist.m3u', 'r') as f:
        for line in f:
            if line.startswith('#EXTINF'):
                # Extract channel name
                name = line.split(',')[-1].strip()
                print(f"  - {name}")
