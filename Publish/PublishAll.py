import os
import io

#Environment variables
path = './KSBPMDocuments'
navigationfile = './Assets/navigation.md'
htmlheaderfile = './Assets/html-header.md'
htmlfooterfile = './Assets/html-footer.md'
mergedfile = 'Publish/StatistikProduktionsStödet.md'
mergedfilehtml = 'Publish/StatistikProduktionsStödet.html'
filenames = []
encodeing = "UTF-8"
header = ""
footer = ""
htmlexport = False

#Remove file
if os.path.exists(mergedfile):
    os.remove(mergedfile)
    print('Cleaning...')

#Export to html
if htmlexport == True:
    #Read the header for html
    with open(htmlheaderfile, encoding=encodeing) as hf:
        header = hf.read()
    #Read the footer for html
    with open(htmlfooterfile, encoding=encodeing) as ff:
        footer = ff.read() 

#Read the header file that will be apended to all files
with open(navigationfile, encoding=encodeing) as fp:
    data = header + "\n" + fp.read()
  
# List directory files
for root, directories, files in os.walk(path, topdown=True):
	for name in files:
		filenames.append(os.path.join(root, name))

print(filenames)        

# Open file in write mode, files must come in the right order, navigation.md first, then start.md
with open(mergedfile, 'w', io.DEFAULT_BUFFER_SIZE, encoding=encodeing) as outfile:
  
    # Iterate through list
    for names in filenames:
  
        # Open each file in read mode and append header navigation
        with open(names, encoding=encodeing) as infile:
            
            outfile.write(data + "\n" + infile.read())
 
        outfile.write("\n")

if htmlexport == True:
    #Read the footer for html
    with open(mergedfilehtml, 'w', io.DEFAULT_BUFFER_SIZE, encoding=encodeing) as ofp:
        ofp.write(data + "\n" + footer)
    ofp.write("\n")

print('Done!')

