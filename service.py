import os
from collections import Counter,defaultdict

class File_analyser:
    def __init__(self,path):
        self.path=path

        self.datas={'files_scanned':int,'total_size':int,
               'top_3_largest_files':list[int],'top_3_words':list[str]}
        
    def __len__(self,all_files):

        return len(all_files)
    
    def get_files (self)->list[tuple]:
        all_files:list[tuple]=[]
        total=0  
        for root,dirs,files in os.walk(self.path):
            for file in files:
                whole_path=os.path.join(root,file) 

                size=os.path.getsize(whole_path)
                total+=size
                all_files.append((file,size/(1024*1024))) 

        self.datas['total_size']=total
        return all_files
    
    def scanned_file(self,gotten_files):

        len_all_files=len(gotten_files)
        self.datas['files_scanned']=len_all_files

    def getting_most_duplicate_files(self,gotten_files):
        counter=dict(Counter(gotten_files))
        the_most_duplicate_files=sorted(counter.items(),key=lambda x:x[1],reverse=True)[:3]
        self.datas['top_3_words']=[key[0] for key,val in the_most_duplicate_files]

    
    def getting_largest_files(self,gotten_files):
        the_largest_files=sorted(gotten_files,key=lambda x:x[1],reverse=True)[:3]
        self.datas['top_3_largest_files']=[key for key,val in the_largest_files]

        return self.datas   