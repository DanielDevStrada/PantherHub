::: mermaid
 graph TB;
 A[Login] --> |Has account| B{Home}
 A --> |Invalid| A
 A --> |New account| C[Survey]
 C --> |Add to DB|B
 B --> H(Campus map)
 B --- E(Favorites)
 B --- F(Search bar)
 B --- G(Suggested resources)
 B --> D(Account info)
 B --> |Logout| A
 D --> K(Delete account)
 D --> J(Edit info)
 K --> |Remove from DB|A 
 J --> |Update DB|B
 F --> |Store cookies|L(Search results)
:::

**_Resources_**
|**Resource**|**Address**|**Phone #**|**Tags**|
|--|--|--|--| 
| Academic catalog | https://catalog.uwm.edu/ |  |  |  
| Department chairs | https://uwm.edu/academicaffairs/wp-content/uploads/sites/32/2024/08/24-25-Department-Chair-List.pdf |  |  |  
| UWM website | https://uwm.edu |  |  |  
| Drop-in tutoring | https://uwm.edu/studentsuccess/tutoring-and-supplemental-instruction/drop-in-tutoring/ |  |  | 
| Tutoring sign-up | https://uwm.edu/studentsuccess/tutoring-and-supplemental-instruction/small-group-tutoring/ |  |  |