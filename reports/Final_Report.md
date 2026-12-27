# Zippto Night Owl
## Midnight to 4 AM Business Analysis

**Project:** Zippto Night Owl  
**Hackathon:** India AI Open 2026  
**Analysis Period:** 16 Weeks  
**Night Operations:** 12:00 AM – 4:00 AM IST  
**Night Launch Date:** 28 September 2026

---

# 1. Executive Summary

This project analyzes Zippto's business performance, with a special focus on its midnight-to-4 AM delivery operations.

The analysis covers 316,981 cleaned delivered orders across 16 weeks. During the launch period, Zippto recorded 173,726 delivered orders, approximately ₹94.99 million in Net GMV, and ₹23.40 million in Net Revenue.

The overall contribution margin was ₹77.13 per order. However, night operations generated a negative contribution margin of ₹21.52 per order, compared with a positive ₹97.17 per order during daytime operations.

Night orders accounted for 16.89% of launch-period orders. Hyderabad recorded the weakest night contribution margin at -₹52.14 per order.

The free-delivery experiment showed a 14.85% increase in night-order frequency. However, the conversion-rate difference was not statistically significant, and the weekly lift declined over time.

**Key conclusion:** Night operations show customer demand, but the current cost structure is not financially sustainable. Cost optimization and further experimentation are recommended before expansion.

---

# 2. Data Cleaning and Methodology

The analysis used the provided raw order, delivery, refund, experiment, and cost datasets.

### Data Cleaning Activities

- Removed duplicate order records.
- Removed test orders.
- Standardized city names.
- Converted timestamps into Indian Standard Time (IST).
- Identified delivered orders.
- Matched refund records with their original orders.
- Separated daytime and nighttime orders.
- Validated cleaned datasets before calculating business metrics.

### Business Definitions

- **Night orders:** Orders placed between 12:00 AM and 4:00 AM IST.
- **Day orders:** Orders placed outside the night period.
- **Launch period:** Orders placed on or after 28 September 2026.
- **Net GMV:** GMV minus refunds.
- **Contribution:** Net revenue minus rider cost, packaging cost, and applicable night store cost.
- **Night repeat customer:** A customer who placed at least two night orders during the launch period.

Only delivered orders were used for the main business analysis. Refund records were treated separately and matched with their original orders.

---

# 3. Business Questions and Answers

## Q1. How many delivered orders are there after cleaning?

**Answer: 316,981**

**Query / Calculation:**
Count the rows in the cleaned delivered-orders dataset after removing duplicates, test orders, and invalid records.

```python
total_cleaned_orders = len(delivered_orders_cleaned)
```

## Q2. What is the Net GMV by city since launch?

**Answer:**

| City | Net GMV |
|---|---:|
| Bengaluru | ₹32,123,771.74 |
| Mumbai | ₹29,164,027.49 |
| Gurugram | ₹17,017,372.66 |
| Hyderabad | ₹16,815,852.52 |

**Query / Calculation:**

Match refund records to their original delivered orders using the order ID. Calculate GMV minus refunds and group the results by city.

```python
net_gmv = (
    launch_gmv_by_city
    - refunds_matched_to_launch_orders_by_city
)
```

## Q3. What share of orders since launch are night orders?

**Answer: 16.89%**

**Query / Calculation:**

```python
night_share = (
    night_orders_count / total_launch_orders
) * 100
```

Night orders: 29,343  
Total launch orders: 173,726

## Q4. What is the average order value of night and day orders?

**Answer:**

| Order Type | Average Order Value |
|---|---:|
| Day | ₹575.30 |
| Night | ₹475.08 |

**Query / Calculation:**

Calculate total GMV divided by the number of orders separately for day and night.

```python
aov = total_gmv / order_count
```

## Q5. What is the on-time delivery percentage for night and day orders?

**Answer:**

| Order Type | On-Time Percentage |
|---|---:|
| Day | 66.58% |
| Night | 80.31% |

**Query / Calculation:**

Count deliveries completed within the promised delivery minutes and divide by the number of valid delivery records.

```python
on_time_percentage = (
    on_time_deliveries / valid_deliveries
) * 100
```

Records with missing delivery or promised-time values are excluded from this calculation.

## Q6. What is the contribution margin per order for night and day?

**Answer:**

| Order Type | Contribution per Order |
|---|---:|
| Day | ₹97.17 |
| Night | -₹21.52 |

**Query / Calculation:**

```python
contribution = (
    net_revenue
    - rider_cost
    - packaging_cost
    - night_store_cost
)

contribution_per_order = contribution / order_count
```

Night store costs include applicable store-night costs, including store-nights without orders.

## Q7. Which city has the most negative contribution margin per night order?

**Answer: Hyderabad (-₹52.14)**

**Query / Calculation:**

Group night contribution by city, calculate contribution per night order, and sort in ascending order.

```python
city_results = city_night_margin.sort_values(
    "Margin Per Order"
)
```

## Q8. What is the night repeat rate?

**Answer: 85.72%**

**Query / Calculation:**

Identify customers with at least one night order. Count how many placed two or more night orders.

```python
repeat_rate = (
    repeat_customers / night_customers
) * 100
```

## Q9. What is the refund rate for night and day orders?

**Answer:**

| Order Type | Refund Rate |
|---|---:|
| Day | 1.83% |
| Night | 2.72% |

**Query / Calculation:**

Match refund records with original delivered orders, classify them by the original order's time period, and calculate:

```python
refund_rate = (
    refunded_gmv / original_gmv
) * 100
```

## Q10. How many duplicate order rows were removed?

**Answer: 3,702**

**Query:**

```python
duplicate_count = raw_orders["order_id"].duplicated().sum()
```

The duplicate count was calculated using the raw orders dataset.

## Q11. How many raw rows have timestamps stamped in UTC?

**Answer: 102,224**

**Query:**

```python
utc_count = (
    raw_orders["created_at"]
    .astype(str)
    .str.endswith("Z")
    .sum()
)
```

The raw orders dataset was used because the question specifically asks for raw rows.

## Q12. How many night orders per assigned user did the free-delivery and control groups place, and what was the percentage lift?

**Answer:**

| Experiment Group | Night Orders per Assigned User |
|---|---:|
| Control | 0.650129 |
| Free Delivery | 0.746706 |

**Frequency Lift: 14.85%**

**95% Confidence Interval: 10.1% – 19.8%**

**Query / Calculation:**

```python
frequency_lift = (
    (free_delivery_frequency - control_frequency)
    / control_frequency
) * 100
```

The conversion-rate comparison produced a p-value of 0.3773, which is not statistically significant at the 5% level.

---

# 4. Key Business Insights

### 4.1 Night Operations Are Not Currently Profitable

Night contribution margin is -₹21.52 per order, while daytime contribution margin is ₹97.17 per order.

This indicates that the current night operating model requires cost optimization.

### 4.2 Hyderabad Needs Attention

Hyderabad has the lowest night contribution margin at -₹52.14 per order.

City-level cost and operational performance should be investigated before expansion.

### 4.3 Night Delivery Performance Is Better

Night on-time delivery is 80.31%, compared with 66.58% during the day.

This indicates better on-time performance during the night period in the analyzed dataset.

### 4.4 Night Customers Show Repeat Behaviour

The night repeat rate is 85.72%, indicating strong repeat participation among customers who placed night orders.

### 4.5 Free Delivery Needs Further Testing

The free-delivery group showed a 14.85% increase in night-order frequency. However, conversion improvement was not statistically significant.

The weekly lift also declined over time, suggesting that the initial increase may not be sustained.

---

# 5. Recommendations

1. **Optimize Night Operating Costs:** Review rider, packaging, and store operating costs.
2. **Investigate Hyderabad:** Analyze city-specific operational inefficiencies and cost drivers.
3. **Avoid Immediate Large-Scale Expansion:** Improve night contribution margin before expanding operations.
4. **Continue Controlled Experiments:** Test alternative delivery incentives and measure their long-term impact.
5. **Monitor Key Metrics:** Track contribution margin, on-time delivery, refund rate, and repeat behaviour.
6. **Evaluate City-Level Performance:** Make expansion decisions using individual city economics rather than overall demand alone.

---

# 6. CFO Memo

**Subject: Financial Performance and Expansion Recommendation for Night Operations**

**To:** Chief Financial Officer  
**From:** Zippto Night Owl Analytics Team  
**Date:** 27 December 2026

## Executive Financial Summary

During the launch period, Zippto recorded 173,726 delivered orders, approximately ₹94.99 million in Net GMV, and ₹23.40 million in Net Revenue.

The overall contribution margin was ₹77.13 per order. However, night operations generated a negative contribution margin of ₹21.52 per order, compared with ₹97.17 per order during daytime operations.

Night orders represented 16.89% of total launch-period orders.

## Major Findings

- Night contribution margin is negative under the current cost structure.
- Hyderabad has the weakest night contribution margin at -₹52.14 per order.
- Night on-time delivery is 80.31%, higher than the daytime rate of 66.58%.
- Night repeat rate is 85.72%.
- Free delivery increased night-order frequency by 14.85%, with a 95% confidence interval of 10.1%–19.8%.
- The conversion-rate difference was not statistically significant (p = 0.3773).

## Financial Recommendation

The current night operating model should not be expanded without cost improvements.

Management should prioritize reducing night operating costs, investigate Hyderabad's negative contribution, and conduct additional controlled experiments before making large-scale expansion decisions.

Although night operations demonstrate customer demand and repeat behaviour, sustainable profitability must remain the primary expansion criterion.

---

# 7. AI Usage and Verification

AI tools were used as supporting tools during the development and analysis of this project.

### AI Assistance

- Understanding the business problem and defining the analysis workflow.
- Supporting Python and Pandas code development.
- Explaining statistical concepts and experiment results.
- Assisting with dashboard development and presentation.
- Reviewing business insights and recommendations.

### Verification Process

- Validated cleaned data counts against the raw datasets.
- Independently checked duplicate order IDs using the raw orders dataset.
- Independently checked UTC timestamp counts using raw timestamps.
- Matched refunds with their original orders.
- Checked city-wise and time-band contribution calculations.
- Reviewed experiment frequency lift, confidence interval, and conversion p-value.
- Compared dashboard metrics with generated analytical reports.

All final reported values were checked against the project's analysis outputs. AI assistance was used to support the work; final calculations and interpretations were reviewed against the datasets.

---

# 8. Conclusion

Zippto Night Owl analysis demonstrates that night operations have meaningful customer demand, strong repeat behaviour, and better on-time delivery performance in the analyzed period.

However, negative contribution margins indicate that demand alone is not sufficient to justify expansion.

The business should focus on operational efficiency, city-level cost optimization, and further controlled experiments to build a financially sustainable night-delivery model.

**Final Recommendation:** Optimize first, validate profitability, and then consider expansion.