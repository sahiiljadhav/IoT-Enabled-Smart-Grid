# Results and Discussion

## Results ✅
We evaluate LSTM regressors trained with 168-hour (weekly) and 24-hour (daily) input windows on a held-out test set and report standard regression metrics.

| Window | RMSE | MAE | R² |
|---|---:|---:|---:|
| **168h** | **16.2138** | **13.6637** | **0.00038** |
| **24h**  | **16.2179** | **13.6882** | **-0.00516** |

- The 168-hour model produces a **consistent but marginal** improvement in RMSE and MAE compared to the 24-hour ablation.

## Discussion 🔧
- R² values close to zero are expected in this application because the published **Energy_Efficiency_Score** is largely **policy-driven and rule-based**; short-term IoT measurements explain only a small fraction of its variance. Exogenous factors and measurement noise further reduce the predictable signal captured by a purely data-driven regressor.
- Despite limited explainability, we evaluated deep learning to (a) test whether non-linear temporal patterns and lagged dependencies provide additional signal beyond simple baselines, and (b) quantify the marginal benefit of weekly context versus daily context under the same preprocessing and feature set. Results indicate only modest gains from longer temporal context.

## Limitations ⚠️
- Predictability is constrained by operational policies and rule-based target construction; this limits achievable R² even with more flexible models.
- Single-dataset evaluation (one year, hourly resolution) restricts generalizability; results should be interpreted as indicative rather than definitive.
- No closed-loop control or optimization was performed — the study evaluates forecasting capability only, not downstream control impact.

## Conclusion ✨
- We trained and compared LSTM models using 168h and 24h input windows and reported RMSE, MAE, and R². The 168h window yields marginal improvements in RMSE/MAE but does not materially increase R².
- Emphasis is on practical insight: weekly temporal context adds limited predictive value for this policy-driven target under the current data and features.
- Future work should focus on **control-aware ML** (closed-loop optimization, surrogate models), richer datasets (longer/higher-fidelity records, exogenous variables), and integration with optimization pipelines rather than further unconstrained accuracy claims.

*Tone: technical, concise, and conservative — suitable for an IEEE conference write-up.*
