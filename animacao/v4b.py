import v4,sys
from v4 import *
def bon(i,flip=False,z=1.):
    q=('b2',i,z)
    if i==2: return v4_bon(i,flip,z)
    if q not in S:
        x,y,w,h={0:(42,167,396,634),4:(502,166,389,635),1:(61,880,361,666),5:(517,916,360,630)}[i];a=cv2.cvtColor(cv2.imread('g/quatro.png',-1),cv2.COLOR_BGRA2RGBA)[y:y+h,x:x+w].copy();a[...,3]=np.where(a[...,3]>140,255,0)
        H_=int(355*z*h/634);S[q]=cv2.resize(a,(int(w*H_/h),H_),interpolation=cv2.INTER_AREA)
    return S[q]
v4_bon=v4.bon;v4.bon=bon
if __name__=='__main__':
    if sys.argv[1]=='p':cv2.imwrite('t.png',cv2.resize(np.hstack([q3(k,t) for k,t in((25,3.2),(25,5),(26,1.5),(26,3.4))]),None,fx=.4,fy=.4,interpolation=3)[...,::-1]);sys.exit()
    k=int(sys.argv[1]);n=round(D[k]*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',f'v4/n{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(q3(k,i/FPS).tobytes())
    p.stdin.close();print(k,p.wait())
