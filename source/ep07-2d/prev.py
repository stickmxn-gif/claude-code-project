from PIL import Image,ImageDraw
im=Image.new('RGB',(1580,420),'#F4F1EA')
for k in range(5):
    a=Image.open(f'/home/user/claude-code-project/profile/2d/profile-{k+1}.png').convert('RGB');m=Image.new('L',(1080,1080),0);ImageDraw.Draw(m).ellipse((0,0,1079,1079),fill=255)
    for z,x,y in((290,15,20),(80,120,325)):im.paste(a.resize((z,z),3),(15+k*312+(x if z<200 else 0),y),m.resize((z,z),3))
im.save('/home/user/claude-code-project/profile/2d/preview.png')
