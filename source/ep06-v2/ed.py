def ed(f,rs):
    s=open(f).read()
    for a,b in rs:
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
