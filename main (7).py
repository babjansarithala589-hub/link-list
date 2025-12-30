class solution:
    def deletenode(self,head,x):
        #code here
        if head is none and head.next is none:
            return none
            if x==1:
                return head.next
                temp=head
                cnt=1 
                while cnt<-1 and temp.next!=none:
                    temp=temp.next
                    cnt+=1 
                    if temp.next!=none:
                        temp.next=temp.next.next
                        return head 