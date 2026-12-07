# Iccv1instructionsMandates

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mandate_id** | **str** | (Required) Unique identifier with in the context of a purchase-intent for the mandate.   Assigned by Partner. Id shall not be reused when a mandate is updated/deleted.   The service does not check for reuse, so your integration must generate a new mandateId for each new or changed mandate.  | 
**preferred_merchant_name** | **str** | (Optional) User merchant preference. | [optional] 
**merchant_category** | **str** | (Optional) Merchant category Description. | [optional] 
**merchant_category_code** | **str** | (Optional) Merchant category Code. Once it is checked, it has to be valid merchant category code. Ex:\&quot; 5311\&quot; | [optional] 
**decline_threshold** | [**Iccv1instructionsDeclineThreshold**](Iccv1instructionsDeclineThreshold.md) |  | 
**recurring_payment_information** | [**Iccv1instructionsRecurringPaymentInformation**](Iccv1instructionsRecurringPaymentInformation.md) |  | [optional] 
**effective_until_time** | **str** | (Required) UTC time in Unix epoch seconds, maximum 12 characters. The maximum allowed duration varies by region.   Must be a future time when you initiate or update a purchase intent. If it is in the past, the request is rejected with HTTP 400 and the message \&quot;effectiveUntilTime must be a future time\&quot;; send a future value and retry.   Once this time passes, retrieving payment credentials for the purchase intent returns a DECLINED status; create a new purchase intent.  | 
**quantity** | **str** | (Optional) Quantity of the product. | [optional] 
**description** | **str** | (Required) Description of the product. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


