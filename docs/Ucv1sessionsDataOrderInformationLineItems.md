# Ucv1sessionsDataOrderInformationLineItems

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**product_code** | **str** | Code identifying the product. | [optional] 
**product_name** | **str** | Name of the product. | [optional] 
**product_sku** | **str** | Stock Keeping Unit identifier | [optional] 
**quantity** | **int** | Quantity of the product | [optional] 
**unit_price** | **str** | Price per unit | [optional] 
**unit_of_measure** | **str** | Unit of measure (e.g. EA, KG, LB) | [optional] 
**total_amount** | **str** | Total amount for the line item | [optional] 
**tax_rate** | **str** | The tax rate of an item. Maximum of 2 decimal places. Valid range is 0 or 0.01 to 99.99.  | [optional] 
**shipping_country_code** | **str** | Country where item will be shipped | [optional] 
**tax_amount** | **str** | Tax amount applied | [optional] 
**tax_applied_after_discount** | **str** | Indicates if tax applied after discount | [optional] 
**tax_status_indicator** | **str** | Tax status indicator | [optional] 
**tax_type_code** | **str** | Tax type code | [optional] 
**amount_includes_tax** | **bool** | Indicates if amount includes tax | [optional] 
**type_of_supply** | **str** | Type of supply | [optional] 
**commodity_code** | **str** | Commodity code | [optional] 
**discount_amount** | **str** | Discount amount applied | [optional] 
**discount_applied** | **bool** | Indicates if discount applied | [optional] 
**discount_rate** | **str** | Discount rate applied | [optional] 
**invoice_number** | **str** | Invoice number for the line item | [optional] 
**tax_details** | [**Upv1capturecontextsDataOrderInformationTaxDetails**](Upv1capturecontextsDataOrderInformationTaxDetails.md) |  | [optional] 
**fulfillment_type** | **str** | Fulfillment type | [optional] 
**weight** | **str** | Weight of the product | [optional] 
**weight_identifier** | **str** | Weight identifier | [optional] 
**weight_unit** | **str** | Unit of weight of the product | [optional] 
**reference_data_code** | **str** | Reference data code | [optional] 
**reference_data_number** | **str** | Reference data number | [optional] 
**unit_tax_amount** | **str** | Unit tax amount | [optional] 
**product_description** | **str** | Description of the product | [optional] 
**gift_card_currency** | **str** | Gift card currency | [optional] 
**shipping_destination_types** | **str** | Shipping destination types | [optional] 
**shipping_preference** | **str** | Optional field that specifies how the shipping address is handled during PayPal checkout.  Possible values (case-sensitive): - &#x60;GET_FROM_FILE&#x60;: Uses the shipping address available from the customer&#39;s PayPal account. - &#x60;SET_PROVIDED_ADDRESS&#x60;: Uses the shipping address supplied in the &#x60;shipTo&#x60; object. The customer cannot change this address during PayPal checkout. A &#x60;shipTo&#x60; address must be provided when using this value; otherwise, PayPal will not be presented as an available payment option within Unified Checkout. - &#x60;NO_SHIPPING&#x60;: No shipping address is required. Use this value for transactions such as digital goods or services.  **Default behavior**  If &#x60;shippingPreference&#x60; is omitted: - If &#x60;requestShipping&#x60; &#x3D; &#x60;false&#x60;, Unified Checkout uses &#x60;NO_SHIPPING&#x60;. - If &#x60;requestShipping&#x60; is &#x60;true&#x60; and a &#x60;shipTo&#x60; address is provided, Unified Checkout uses &#x60;SET_PROVIDED_ADDRESS&#x60;. - If &#x60;requestShipping&#x60; is &#x60;true&#x60; and no &#x60;shipTo&#x60; address is provided, Unified Checkout uses &#x60;GET_FROM_FILE&#x60;.  | [optional] 
**gift** | **bool** | Indicates if item is a gift | [optional] 
**passenger** | [**Upv1capturecontextsDataOrderInformationPassenger**](Upv1capturecontextsDataOrderInformationPassenger.md) |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


