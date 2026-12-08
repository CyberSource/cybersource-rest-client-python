# Iccv1credentialsforinstructionMandates

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mandate_id** | **str** | (Required) Unique identifier for this mandate within this request. Generate a new mandateId for each new or changed mandate; do not reuse one. | 
**preferred_merchant_name** | **str** | (Optional) User merchant preference. | [optional] 
**merchant_category** | **str** | (Optional) Merchant category description. | [optional] 
**decline_threshold** | [**Iccv1instructionsDeclineThreshold**](Iccv1instructionsDeclineThreshold.md) |  | 
**recurring_payment_information** | [**Iccv1instructionsRecurringPaymentInformation**](Iccv1instructionsRecurringPaymentInformation.md) |  | [optional] 
**effective_until_time** | **str** | (Required) UTC time in Unix epoch seconds, maximum 12 characters. The maximum allowed duration varies by region.   Must be a future time. If it is in the past, the request is rejected with HTTP 400 and the message \&quot;effectiveUntilTime must be a future time\&quot;; send a future value and retry.  | 
**quantity** | **str** | (Optional) Quantity of the product. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


