from v3 import *
import v3
def ideia(b,t,t0):
    a=lp(t,t0,t0+.15)
    if a>0:b[:560]=(b[:560]*(1-(.55*a)*np.linspace(1,0,560)[:,None,None])).astype(np.uint8);cen(b,tt('COMENTE A','px700',30,CL,3),540,210-int(20*(1-a)),a);cen(b,tt('SUA IDEIA','px700',44,(255,220,120),3),540,325-int(20*(1-a)),a)
    return b
def render(dst,k,D):
    n=round(D[k]*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',f'{dst}/t{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(q3(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(f'{dst}/t{k}.mp4',f'{dst}/c{k}.mp4');print(k,n)
