::: mermaid
 graph TB;
 A[Login] --> |Has account| B{Home}
 A --> |Invalid| A
 A --> |New account| C[Survey]
 C --> |Add to DB|B
 B --> H(Campus map)
 B --- E(Recently viewed)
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
