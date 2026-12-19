import glob
old='web.loadUrl("https://lenzy.infy.click/");'
new='try{ java.io.InputStream is=getAssets().open("index.html"); java.io.ByteArrayOutputStream bo=new java.io.ByteArrayOutputStream(); byte[] buf=new byte[8192]; int n; while((n=is.read(buf))>0)bo.write(buf,0,n); web.loadDataWithBaseURL("https://lenzy.infy.click/",bo.toString("UTF-8"),"text/html","UTF-8",null); }catch(Exception e){ web.loadUrl("https://lenzy.infy.click/"); }'
for f in glob.glob('project/**/MainActivity.java', recursive=True):
    s=open(f).read()
    if old in s:
        open(f,'w').write(s.replace(old,new)); print('patched',f)
