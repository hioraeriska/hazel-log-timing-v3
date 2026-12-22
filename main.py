import glob, re
file, = glob.glob('/input/*')
print(sum(map(int, re.findall(r'took=(\d+)ms', open(file).read()))), file = open(file.replace('in','out'),'w'))