# Independent least-squares reference. Only Julia's standard library is needed.
using LinearAlgebra
x = collect(0.0:4.0)
y = [1.0, 4.0, 4.0, 8.0, 8.0]
intercept, slope = hcat(ones(length(x)), x) \ y
predictions = intercept .+ slope .* [5.0, 6.0]
@assert all(abs.(predictions .- [10.4, 12.2]) .< 1e-8)
println(round.(predictions, digits=8))
