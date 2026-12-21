# DC459 Testing Documentation

Embedded screenshots are identified by filename; the original image files are supplied separately.

## BPP01

## Equivalence Partitioning

BPP-01 \| 12 test methods passed in the reported run. Rejected inputs must leave basket data unchanged and return no product.

| User story | Test ID | Partition tested          | Input                                | Expected result                            | Actual result | Status | Evidence                                                     |
|------------|---------|---------------------------|--------------------------------------|--------------------------------------------|---------------|--------|--------------------------------------------------------------|
| BPP-01     | EP-01   | Recognised barcode        | “5001234567890”, default quantity    | Milk added; £1.50; quantity 1              | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png \[Screenshot: image1.png\] |
| BPP-01     | EP-02   | Empty barcode             | ““, 1                                | Barcode cannot be empty.                   | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-03   | Non-string barcode        | 5001234567890 (integer), 1           | Barcode must be a string.                  | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-04   | Non-numeric barcode       | “ABC123”, 1                          | Barcode must contain only digits.          | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-05   | Unknown numeric barcode   | “9999999999999”, 1                   | Product barcode not recognised.            | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-06   | Positive integer quantity | Milk barcode, 3                      | Milk added; quantity 3                     | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-07   | Negative quantity         | Milk barcode, -3                     | Quantity must be a positive integer.       | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-08   | Decimal quantity          | Milk barcode, 2.5                    | Quantity must be a positive integer.       | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-09   | Boolean quantity          | Milk barcode, True                   | Quantity must be a positive integer.       | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-10   | Repeated scan             | Milk barcode twice, default quantity | One basket entry; quantity 2               | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-11   | Unavailable product       | “5001234567891”, 1                   | Product is unavailable.                    | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |
| BPP-01     | EP-12   | Preserve existing basket  | Add 2 Milk; scan “9999999999999”, 1  | Unknown barcode rejected; basket unchanged | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                            |

## Boundary Value Analysis

BPP-01 \| Milk: stock 20, maximum 5; Bread: stock 3, maximum 10; Eggs: stock 0, maximum 5.

Barcodes: Milk 5001234567890; Bread 5001234567891; Eggs 5001234567892.

| User story | Test ID | Boundary tested                 | Input             | Expected result                             | Actual result | Status | Evidence                                                      |
|------------|---------|---------------------------------|-------------------|---------------------------------------------|---------------|--------|---------------------------------------------------------------|
| BPP-01     | BVA-01  | Below minimum                   | Milk, q=0         | Quantity must be a positive integer.        | As expected   | Pass   | \[Screenshot: image2.png\]; BPP01_EP_04_Successful_Retest.png |
| BPP-01     | BVA-02  | At minimum                      | Milk, q=1         | Accepted; total 1                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-03  | Above minimum                   | Milk, q=2         | Accepted; total 2                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-04  | Below maximum                   | Milk, q=4         | Accepted; total 4                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-05  | At maximum                      | Milk, q=5         | Accepted; total 5                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-06  | Above maximum                   | Milk, q=6         | Maximum quantity exceeded.                  | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-07  | Below stock limit               | Bread, q=2        | Accepted; total 2                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-08  | At stock limit                  | Bread, q=3        | Accepted; total 3                           | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-09  | Above stock limit               | Bread, q=4        | Insufficient product stock.                 | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-10  | Zero stock                      | Eggs, q=1         | Product is unavailable.                     | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-11  | Repeated scan at maximum        | Milk, q=4 then 1  | Accepted; totals 4 then 5                   | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-12  | Repeated scan above maximum     | Milk, q=5 then 1  | Maximum quantity exceeded; total remains 5  | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-13  | Repeated scan at stock limit    | Bread, q=2 then 1 | Accepted; totals 2 then 3                   | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |
| BPP-01     | BVA-14  | Repeated scan above stock limit | Bread, q=3 then 1 | Insufficient product stock; total remains 3 | As expected   | Pass   | BPP01_EP_04_Successful_Retest.png                             |

## Category Partitioning

BPP-01 \| Milk: 5001234567890 (stock 20, max 5); Bread: 5001234567891 (stock 3, max 10); Eggs: 5001234567892 (stock 10, max 4, unavailable). Fresh basket per test.

| User story | Test ID | Category combination                  | Input                            | Expected result                                   | Actual result / status | Evidence                                                 |
|------------|---------|---------------------------------------|----------------------------------|---------------------------------------------------|------------------------|----------------------------------------------------------|
| BPP-01     | CP-01   | Available product; empty basket       | Milk × 2                         | Accepted; quantity 2; one entry                   | As expected / Pass     | \[Screenshot: image3.png\]; BPP01_CP_01_Test_Results.png |
| BPP-01     | CP-02   | Unavailable product; valid quantity   | Eggs × 2                         | Product is unavailable.                           | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-03   | Insufficient stock; within maximum    | Bread × 4                        | Insufficient product stock.                       | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-04   | Sufficient stock; above maximum       | Milk × 6                         | Maximum quantity exceeded.                        | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-05   | Existing product; within limit        | Milk × 2, then × 2               | Accepted; quantity 4; one entry                   | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-06   | Existing product; above limit         | Milk × 4, then × 2               | Maximum quantity exceeded; retains 4.             | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-07   | Different product; existing basket    | Milk × 2, then Bread × 1         | Two entries; quantities 2 and 1.                  | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-08   | Unknown barcode; existing basket      | Milk × 2, then 9999999999999 × 1 | Product barcode not recognised; retains Milk × 2. | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-09   | Unavailable product; invalid quantity | Eggs × 0                         | Quantity must be a positive integer.              | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |
| BPP-01     | CP-10   | Stock and maximum both exceeded       | Milk × 21                        | Insufficient product stock.                       | As expected / Pass     | BPP01_CP_01_Test_Results.png                             |

## Random Testing

BPP-01 \| Seed: 42 (reset per method) \| 100 iterations per method; RT-06 uses five scans per iteration. Milk: stock 20, maximum 5, available, barcode 5001234567890.

| User story | Test ID | Test category            | Input                                                     | Expected result                                                                                                           | Actual result / status | Evidence                                                      |
|------------|---------|--------------------------|-----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------|---------------------------------------------------------------|
| BPP-01     | RT-01   | Valid quantities         | Milk; integer 1–5; fresh basket each iteration            | Accept; returned and stored quantity equal input.                                                                         | As expected / Pass     | \[Screenshot: image4.png\]; BPP01_RT_02_Successful_Retest.png |
| BPP-01     | RT-02   | Negative quantities      | Milk; integer −1000 to −1                                 | Reject: Quantity must be a positive integer.                                                                              | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |
| BPP-01     | RT-03   | Excessive quantities     | Milk; integer 6–20                                        | Reject: Maximum quantity exceeded.                                                                                        | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |
| BPP-01     | RT-04   | Unknown barcodes         | Numeric strings 1000000000000–4999999999999; quantity 1   | Reject: Product barcode not recognised.                                                                                   | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |
| BPP-01     | RT-05   | Alphabetical barcodes    | Random A–Z strings, length 1–20; quantity 1               | Reject: Barcode must contain only digits.                                                                                 | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |
| BPP-01     | RT-06   | Repeated scans           | 100 fresh baskets; five scans each; quantity 1–5 per scan | Accept if cumulative quantity ≤5; otherwise reject with maximum quantity message. Stored quantity matches expected total. | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |
| BPP-01     | RT-07   | Preserve existing basket | Add 2 Milk first; then quantities −1000 to 0              | Reject: Quantity must be a positive integer. Original basket unchanged.                                                   | As expected / Pass     | BPP01_RT_02_Successful_Retest.png                             |

## Statement Testing

BPP-01 \| Basket Management and Product Scanning \| 15 test methods

Default fixture: Milk, barcode 5001234567890, stock 20, maximum 5, available=True. ST-03–11 use quantity 1 and also verify rejection, product=None and unchanged basket.

| User story | Test ID | Statement tested            | Input / setup                                                   | Expected result                                                              | Actual / status    | Evidence                                                 |
|------------|---------|-----------------------------|-----------------------------------------------------------------|------------------------------------------------------------------------------|--------------------|----------------------------------------------------------|
| BPP-01     | ST-01   | Successful addition         | Scan Milk, quantity 1                                           | Success; Milk, £1.50, correct barcode and quantity 1; message includes Milk. | As expected / Pass | \[Screenshot: image5.png\]; BPP01_ST_01_Test_Results.png |
| BPP-01     | ST-02   | Existing product update     | Scan Milk, quantities 2 then 3                                  | Both succeed; quantity 5; one basket entry.                                  | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-03   | Invalid product type        | Catalogue entry = “Invalid product”                             | Invalid product information.                                                 | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-04   | Missing required field      | Remove unit_price                                               | Incomplete product information.                                              | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-05   | Invalid product name        | name = “”                                                       | Invalid product name.                                                        | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-06   | Price conversion exception  | unit_price = “invalid”                                          | Invalid product price.                                                       | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-07   | Negative price              | unit_price = “-1.50”                                            | Invalid product price.                                                       | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-08   | Non-finite price            | unit_price = “NaN”                                              | Invalid product price.                                                       | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-09   | Invalid stock               | stock = -1                                                      | Invalid stock information.                                                   | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-10   | Invalid maximum quantity    | max_quantity = 0                                                | Invalid quantity restriction.                                                | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-11   | Invalid availability        | available = “yes”                                               | Invalid availability information.                                            | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-12   | Empty basket retrieval      | Call get_items() on empty basket                                | Returns empty dictionary.                                                    | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-13   | Basket data protection      | Add Milk; change returned quantity to 999; clear returned items | Internal quantity remains 1; one entry remains.                              | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-14   | Failure response helper     | Call \_failure(“Test error.”)                                   | success=False; message=“Test error.”; product=None.                          | As expected / Pass | BPP01_ST_01_Test_Results.png                             |
| BPP-01     | ST-15   | Returned product protection | Add Milk; change result product quantity to 999                 | Internal quantity remains 1.                                                 | As expected / Pass | BPP01_ST_01_Test_Results.png                             |

## Branch Testing

BPP-01 \| Basket Management and Product Scanning. Default input: barcode 5001234567890 (string), quantity 1, Milk, stock 20, maximum 5, available True. Rejections assert success=False, product=None and unchanged basket.

| User story | Test ID | Branch tested              | Input / change               | Expected result                                                                       | Actual / status    | Evidence                                                      |
|------------|---------|----------------------------|------------------------------|---------------------------------------------------------------------------------------|--------------------|---------------------------------------------------------------|
| BPP-01     | BT-01   | Valid input                | Quantity 2                   | Accepted; quantity 2, unit price £1.50.                                               | As expected / Pass | \[Screenshot: image6.png\]; BPP01_BT_02_Successful_Retest.png |
| BPP-01     | BT-02   | Barcode type               | Integer 5001234567890        | Barcode must be a string.                                                             | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-03   | Empty after stripping      | Two spaces                   | Barcode cannot be empty.                                                              | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-04   | Invalid characters         | ABC123                       | Barcode must contain only digits.                                                     | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-05   | Invalid quantity           | Quantity 0                   | Quantity must be a positive integer.                                                  | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-06   | Unknown product            | 9999999999999                | Product barcode not recognised.                                                       | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-07   | Invalid product structure  | Product = \[“Milk”, “1.50”\] | Invalid product information.                                                          | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-08   | Missing required field     | Delete stock field           | Incomplete product information.                                                       | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-09   | Invalid name               | name = 123                   | Invalid product name.                                                                 | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-10   | Price conversion exception | unit_price = “abc”           | Invalid product price.                                                                | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-11   | Negative price             | unit_price = “-2.00”         | Invalid product price.                                                                | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-12   | Invalid stock type         | stock = “20”                 | Invalid stock information.                                                            | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-13   | Invalid maximum            | max_quantity = -1            | Invalid quantity restriction.                                                         | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-14   | Invalid availability type  | available = 1                | Invalid availability information.                                                     | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-15   | Unavailable product        | available = False            | Product is unavailable.                                                               | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-16   | Insufficient stock         | stock = 2; quantity 3        | Insufficient product stock.                                                           | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-17   | Maximum exceeded           | Quantity 6                   | Maximum quantity exceeded.                                                            | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |
| BPP-01     | BT-18   | Existing product update    | Scan quantities 2, 3, then 1 | First two accepted; one entry, quantity 5. Third rejected: Maximum quantity exceeded. | As expected / Pass | BPP01_BT_02_Successful_Retest.png                             |

## Condition Testing

| User Story | Test ID | Condition Tested      | Input         | Expected Result | Actual Result | Status | Evidence                   |
|------------|---------|-----------------------|---------------|-----------------|---------------|--------|----------------------------|
| BPP-01     | CT-01   | Non-ASCII barcode     | 1 2 3 4 5     | Rejected        | Rejected      | Pass   | \[Screenshot: image7.png\] |
| BPP-01     | CT-02   | Alphabetical barcode  | ABC123        | Rejected        | Rejected      | Pass   | \[Screenshot: image7.png\] |
| BPP-01     | CT-03   | Valid numeric barcode | 5001234567890 | Accepted        | Accepted      | Pass   | \[Screenshot: image7.png\] |

## Loop Testing

| User Story | Test ID | Condition Tested       | Expected Result           | Actual Result | Status | Evidence                                                    |
|------------|---------|------------------------|---------------------------|---------------|--------|-------------------------------------------------------------|
| BPP-01     | LT-01   | Zero iterations        | Empty basket returned     | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png \[Screenshot: image8.png\] |
| BPP-01     | LT-02   | Single iteration       | One product returned      | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png                            |
| BPP-01     | LT-03   | Two iterations         | Two products returned     | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png                            |
| BPP-01     | LT-04   | Multiple iterations    | All products returned     | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png                            |
| BPP-01     | LT-05   | Repeated product scans | One basket entry retained | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png                            |
| BPP-01     | LT-06   | Data protection        | Internal data unchanged   | As expected   | Pass   | BPP01_LT_01_All_Tests_Passed.png                            |

## Mutation Testing

| User Story | Test ID | Mutation Tested          | Expected Result | Actual Result | Status | Evidence                                                     |
|------------|---------|--------------------------|-----------------|---------------|--------|--------------------------------------------------------------|
| BPP-01     | MT-00   | Original baseline        | All tests pass  | 103 passed    | Pass   | BPP01_MT_02_Successful_Retest.png \[Screenshot: image9.png\] |
| BPP-01     | MT-01   | Zero quantity validation | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-02   | Barcode validation       | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-03   | Stock limit              | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-04   | Maximum quantity         | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-05   | Product availability     | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-06   | Quantity accumulation    | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |
| BPP-01     | MT-07   | Basket data protection   | Killed          | Killed        | Pass   | BPP01_MT_02_Successful_Retest.png                            |

## Symbolic Execution

| User Story | Test ID | Generated input    | Expected Result              | Actual Result              | Status | Evidence                                                     |
|------------|---------|--------------------|------------------------------|----------------------------|--------|--------------------------------------------------------------|
| BPP-01     | SE-01   | q=0, e=0, s=1, m=1 | Invalid quantity             | Quantity rejected          | Pass   | \[Screenshot: image10.png\] BPP01_SE_01_All_Tests_Passed.png |
| BPP-01     | SE-02   | q=2, e=0, s=1, m=2 | Insufficient stock           | Insufficient product stock | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-03   | q=2, e=0, s=2, m=1 | Maximum exceeded             | Maximum quantity exceeded  | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-04   | q=1, e=0, s=1, m=1 | Successful addition          | Basket quantity: 1         | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-05   | q=1, e=1, s=2, m=2 | Successful repeated scan     | Basket quantity: 2         | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-06   | q=1, e=1, s=2, m=1 | Maximum exceeded             | Maximum quantity exceeded  | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-07   | q=1, e=1, s=1, m=2 | Insufficient stock           | Insufficient product stock | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |
| BPP-01     | SE-08   | q=1, e=0, s=1, m=1 | Successful boundary addition | Basket quantity: 1         | Pass   | BPP01_SE_01_All_Tests_Passed.png                             |

## Concolic Testing

| User Story | Test ID | Seed quantity | Generated quantity | Expected Result     | Actual Result              | Status | Evidence                                                      |
|------------|---------|---------------|--------------------|---------------------|----------------------------|--------|---------------------------------------------------------------|
| BPP-01     | CON-01  | 1             | 0                  | Invalid quantity    | Quantity rejected          | Pass   | BPP01_CON_01_All_Tests_Passed.png \[Screenshot: image11.png\] |
| BPP-01     | CON-02  | 1             | 6                  | Insufficient stock  | Insufficient product stock | Pass   | BPP01_CON_01_All_Tests_Passed.png                             |
| BPP-01     | CON-03  | 1             | 6                  | Maximum exceeded    | Maximum quantity exceeded  | Pass   | BPP01_CON_01_All_Tests_Passed.png                             |
| BPP-01     | CON-04  | 0             | 1                  | Successful addition | Basket quantity: 1         | Pass   | BPP01_CON_01_All_Tests_Passed.png                             |
| BPP-01     | CON-05  | 1             | 4                  | Insufficient stock  | Insufficient product stock | Pass   | BPP01_CON_01_All_Tests_Passed.png                             |
| BPP-01     | CON-06  | 1             | 4                  | Maximum exceeded    | Maximum quantity exceeded  | Pass   | BPP01_CON_01_All_Tests_Passed.png                             |

## Code Coverage Analysis

| Metric              | Metric              | Result                  |
|---------------------|---------------------|-------------------------|
| User Story          | User Story          | BPP-01                  |
|                     |                     |                         |
| Source file         | Source file         | source/basket/basket.py |
| Measurement tool    | Measurement tool    | Coverage.py v7.18.0     |
| Total statements    | Total statements    | 56                      |
| Covered statements  | Covered statements  | 56                      |
| Missing statements  | Missing statements  | 0                       |
| Excluded statements | Excluded statements | 0                       |
| Total branches      | Total branches      | 30                      |
| Covered branches    | Covered branches    | 30                      |
| Partial branches    | Partial branches    | 0                       |
| Statement coverage  | Statement coverage  | 100%                    |
| Branch coverage     | Branch coverage     | 100%                    |
| Overall coverage    |                     | 100%                    |
|                     |                     |                         |

Statement coverage

Branch coverage

Overall coverage

## Cyclomatic Complexity Analysis

| User Story | Class/Method          | Complexity | Grade | Risk | Evidence                                                          |
|------------|-----------------------|------------|-------|------|-------------------------------------------------------------------|
| BPP-01     | Basket.add_product()  | 24         | D     | High | BPP01_CC_01_Cyclomatic_Complexity.png \[Screenshot: image12.png\] |
| BPP-01     | Basket                | 8          | B     | Low  | BPP01_CC_01_Cyclomatic_Complexity.png                             |
| BPP-01     | Basket.get_items()    | 2          | A     | Low  | BPP01_CC_01_Cyclomatic_Complexity.png                             |
| BPP-01     | Basket.\_\_init\_\_() | 1          | A     | Low  | BPP01_CC_01_Cyclomatic_Complexity.png                             |
| BPP-01     | Basket.\_failure()    | 1          | A     | Low  | BPP01_CC_01_Cyclomatic_Complexity.png                             |

Average complexity calculation:

## BPP-02 – Regression Testing

Basket Modification and Automatic Recalculation \| Test evidence record

| User Story | Test ID | Condition Tested                              | Input                               | Expected Result                               | Actual Result                                                      | Status | Evidence                                                                |
|------------|---------|-----------------------------------------------|-------------------------------------|-----------------------------------------------|--------------------------------------------------------------------|--------|-------------------------------------------------------------------------|
| BPP-02     | REG-01  | Baseline before BPP-02 implementation         | Execute all BPP-01 tests            | All 125 tests pass                            | 125 passed in 0.183 s                                              | PASS   | \[Screenshot: image13.png\]; BPP02_REG_01_Baseline_All_Tests_Passed.png |
| BPP-02     | REG-02  | After introducing basket modification methods | Execute all BPP-01 tests            | All 125 tests pass                            | 122 passed; 3 failed in 0.149 s due to duplicated mutation targets | FAIL   | BPP02_REG_02_Initial_Regression_Failure.png                             |
| BPP-02     | REG-03  | Retest after mutation mechanism correction    | Execute eight BPP-01 mutation tests | Eight tests pass; seven mutants killed        | 8 passed in 0.118 s; 7 mutants killed                              | PASS   | BPP02_REG_03_Mutation_Retest_Passed.png                                 |
| BPP-02     | REG-04  | Full regression retest                        | Execute all 125 BPP-01 tests        | All 125 tests pass without failures or errors | 125 passed in 0.193 s; no failures or errors                       | PASS   | BPP02_REG_04_All_Regression_Tests_Passed.png                            |

Regression testing summary

| Metric                 | Result  | Metric           | Result |
|------------------------|---------|------------------|--------|
| Total regression tests | 125     | Final pass rate  | 100%   |
| Initial failures       | 3       | Total mutants    | 7      |
| Final successful tests | 125     | Mutants killed   | 7      |
| Final failed tests     | 0       | Mutants survived | 0      |
| Final execution time   | 0.193 s | Mutation score   | 100%   |

Defect and corrective action record

| Category           | Details                                                                                                                    |
|--------------------|----------------------------------------------------------------------------------------------------------------------------|
| Defect ID          | BPP02-DEF-01                                                                                                               |
| Defect description | Three mutation tests failed following the introduction of BPP-02 functionality.                                            |
| Affected tests     | MT-01, MT-02 and MT-05                                                                                                     |
| Root cause         | The mutation testing mechanism searched the entire Basket class, where validation expressions now occurred multiple times. |
| Affected file      | test_bpp01_mutation.py                                                                                                     |
| Corrective action  | Restricted mutation target selection to the relevant add_product() and get_items() methods.                                |
| Verification       | All eight mutation tests and all 125 regression tests passed.                                                              |
| Defect status      | Resolved                                                                                                                   |

## BPP-02 –Equivalence Partitioning

Black-box testing \| Basket modification and automatic recalculation \| 21 December 2026

Final run: 15/15 passed; 0 failures or errors; 0.001 seconds. Initial basket: two Milk (£1.50 each) and two Bread (£1.20 each), subtotal £5.40.

| User Story | Test ID | Condition Tested         | Input                 | Expected Result                          | Actual Result     | Status | Evidence |
|------------|---------|--------------------------|-----------------------|------------------------------------------|-------------------|--------|----------|
| BPP-02     | EP-01   | Valid quantity increase  | Update 1001 to 4      | Accept; quantity 4; £8.40 subtotal       | Assertions passed | PASS   | E3       |
| BPP-02     | EP-02   | Valid quantity decrease  | Update 1001 to 1      | Accept; quantity 1; £3.90 subtotal       | Assertions passed | PASS   | E3       |
| BPP-02     | EP-03   | Zero quantity            | Update 1001 to 0      | Reject; basket unchanged                 | Assertions passed | PASS   | E3       |
| BPP-02     | EP-04   | Negative quantity        | Update 1001 to -2     | Reject; basket unchanged                 | Assertions passed | PASS   | E3       |
| BPP-02     | EP-05   | Non-integer quantity     | Update 1001 to 2.5    | Reject; basket unchanged                 | Assertions passed | PASS   | E3       |
| BPP-02     | EP-06   | Boolean quantity         | Update 1001 to True   | Reject; basket unchanged                 | Assertions passed | PASS   | E3       |
| BPP-02     | EP-07   | Missing product          | Update 9999 to 2      | Reject; product not in basket; unchanged | Assertions passed | PASS   | E3       |
| BPP-02     | EP-08   | Insufficient stock       | Update 1002 to 6      | Reject; insufficient stock; unchanged    | Assertions passed | PASS   | E3       |
| BPP-02     | EP-09   | Maximum exceeded         | Update 1001 to 6      | Reject; maximum exceeded; unchanged      | Assertions passed | PASS   | E3       |
| BPP-02     | EP-10   | Single removal           | Remove 1001           | Accept; Milk removed; £2.40 subtotal     | Assertions passed | PASS   | E3       |
| BPP-02     | EP-11   | Missing product removal  | Remove 9999           | Reject; basket unchanged                 | Assertions passed | PASS   | E3       |
| BPP-02     | EP-12   | Multiple removal         | Remove \[1001, 1002\] | Accept; empty basket; £0.00 subtotal     | Assertions passed | PASS   | E3       |
| BPP-02     | EP-13   | Invalid multiple removal | Remove \[1001, 9999\] | Reject; no partial removal               | Assertions passed | PASS   | E3       |
| BPP-02     | EP-14   | Duplicate removal        | Remove \[1001, 1001\] | Reject duplicate; basket unchanged       | Assertions passed | PASS   | E3       |
| BPP-02     | EP-15   | Subtotal recalculation   | Update 1001 to 3      | Accept; subtotal £5.40 to £6.90          | Assertions passed | PASS   | E3       |

Test error and retest record

| Stage            | Observed result                   | Cause / corrective action                                       | Evidence |
|------------------|-----------------------------------|-----------------------------------------------------------------|----------|
| Initial run      | 5 passed; 2 errors (EP-05, EP-06) | Incorrect calls to remove_products() with barcode and quantity. | E1       |
| Corrected retest | 7/7 passed                        | Changed both calls to update_quantity().                        | E2       |
| Final run        | 15/15 passed in 0.001 s           | All planned equivalence partitioning tests passed.              | E3       |

Screenshot evidence

\[Screenshot: image14.png\]

E1 — BPP02_BB_01_EP_Initial_Error.png

\[Screenshot: image15.png\]

E2 — BPP02_BB_01_EP_Error_Corrected.png

\[Screenshot: image16.png\]

E3 — BPP02_BB_01_Equivalence_Partitioning.png

The initial errors were in the test code. Actual promotional discount recalculation is not verified by this suite. Inputs and expected results follow the planned tests; verify them against the saved test file.

## BPP-02 – Boundary Value Analysis

Black-box testing \| 21 December 2026 \| 12/12 passed \| 0 failures or errors \| 0.001 seconds

| User Story | Test ID | Condition Tested    | Input              | Expected Result                          | Actual Result     | Status | Evidence                                                             |
|------------|---------|---------------------|--------------------|------------------------------------------|-------------------|--------|----------------------------------------------------------------------|
| BPP-02     | BVA-01  | Below minimum       | Milk: 0            | Reject; basket unchanged                 | Assertions passed | PASS   | \[Screenshot: image17.png\]; BPP02_BB_02_Boundary_Value_Analysis.png |
| BPP-02     | BVA-02  | At minimum          | Milk: 1            | Accept; subtotal £3.90                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-03  | Above minimum       | Milk: 2            | Accept; subtotal £5.40                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-04  | Below maximum       | Milk: 4            | Accept; subtotal £8.40                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-05  | At maximum          | Milk: 5            | Accept; subtotal £9.90                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-06  | Above maximum       | Milk: 6            | Reject; maximum exceeded; unchanged      | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-07  | Below stock         | Bread: 4           | Accept; subtotal £7.80                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-08  | At stock            | Bread: 5           | Accept; subtotal £9.00                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-09  | Above stock         | Bread: 6           | Reject; insufficient stock; unchanged    | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-10  | Empty removal list  | \[\]               | Reject; basket unchanged                 | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-11  | Single removal      | \[“1001”\]         | Accept; subtotal £2.40                   | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |
| BPP-02     | BVA-12  | Remove all products | \[“1001”, “1002”\] | Empty basket; subtotal £0.00; quantity 0 | Assertions passed | PASS   | BPP02_BB_02_Boundary_Value_Analysis.png                              |

## BPP-02 – Category Partition Testing

Black-box testing \| Basket Modification and Automatic Recalculation

12/12 passed (100%) • 0 failures • 0 errors • 0.001 seconds

Fixture: Milk (1001), £1.50, stock 10, maximum 5; Bread (1002), £1.20, stock 5, maximum 10. Initially two of each, unless specified.

| User story | Test ID | Category combination               | Input                             | Expected result                                  | Actual result          | Status | Evidence                                                        |
|------------|---------|------------------------------------|-----------------------------------|--------------------------------------------------|------------------------|--------|-----------------------------------------------------------------|
| BPP-02     | CP-01   | Existing product, valid quantity   | Update 1001 to 3                  | Accept; quantity 3; subtotal £6.90               | Assertions passed (ok) | Pass   | \[Screenshot: image18.png\]; BPP02_BB_03_Category_Partition.png |
| BPP-02     | CP-02   | Existing product, invalid quantity | Update 1001 to −1                 | Reject; positive integer required; unchanged     | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-03   | Missing product, valid quantity    | Update 9999 to 3                  | Reject; not in basket; unchanged                 | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-04   | Insufficient stock                 | Update 1002 to 7                  | Reject; insufficient stock; unchanged            | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-05   | Maximum exceeded                   | Update 1001 to 7                  | Reject; maximum exceeded; unchanged              | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-06   | Product unavailable                | Set 1001 unavailable; update to 3 | Reject; unavailable; unchanged                   | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-07   | Valid single removal               | Remove 1002                       | Accept; Milk remains; subtotal £3.00             | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-08   | Empty basket, single removal       | Remove 1001 from empty basket     | Reject; not in basket; remains empty             | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-09   | Multiple valid barcodes            | Remove \[1001, 1002\]             | Accept; empty basket; subtotal £0.00; quantity 0 | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-10   | Mixed validity removal             | Remove \[1002, 9999\]             | Reject; not in basket; unchanged                 | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-11   | Duplicate barcodes                 | Remove \[1002, 1002\]             | Reject; duplicate barcode; unchanged             | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |
| BPP-02     | CP-12   | Empty removal selection            | Remove \[\]                       | Reject; no products selected; unchanged          | Assertions passed (ok) | Pass   | BPP02_BB_03_Category_Partition.png                              |

## BPP-02 \| Random testing

Sprint 1 • dc459 • 21 December 2026 Observed execution: 8 tests passed, 0 failures, 0 errors, 0.008 seconds.

| User story | Test ID | Condition tested          | Input                        | Expected result                             | Actual result                         | Status | Evidence                                                      |
|------------|---------|---------------------------|------------------------------|---------------------------------------------|---------------------------------------|--------|---------------------------------------------------------------|
| BPP-02     | RT-01   | Valid quantities          | 1–5                          | Quantity updated                            | Runner reported OK                    | PASS   | \[Screenshot: image19.png\]; BPP02_BB_04\_ Random_Testing.png |
| BPP-02     | RT-02   | Invalid quantities        | −100 to 0                    | Rejected; basket unchanged                  | Runner reported OK                    | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-03   | Insufficient stock        | Bread: 6–10                  | Rejected; basket unchanged                  | Runner reported OK                    | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-04   | Maximum quantity exceeded | Milk: 6–10                   | Rejected; basket unchanged                  | Runner reported OK                    | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-05   | Single removal            | Random product               | Selected product removed; subtotal correct  | Runner reported OK; verify assertions | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-06   | Multiple removal          | Random group of 1–2 products | Selected products removed; subtotal correct | Runner reported OK; verify assertions | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-07   | Unknown barcode           | 2000–9999                    | Rejected; basket unchanged                  | Runner reported OK; verify assertions | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
| BPP-02     | RT-08   | Subtotal recalculation    | Milk and Bread: 1–5 each     | Correct subtotal and total quantity         | Runner reported OK; verify assertions | PASS   | BPP02_BB_04\_ Random_Testing.png                              |
