/- A routing step emits one pending parallel batch or a strictly shorter
input. It does not consume an oracle answer. Costs include packing and
the whole terminal computation, including its decoding, when emitted. -/
namespace SingleBatch
variable {X Y : Type}

def route (step : X → Y ⊕ X) (price : X → Nat) (defaultBatch : Y) :
    Nat → X → Y × Nat
  | 0, _ => (defaultBatch, 0)
  | k+1, x =>
    match step x with
    | .inl y => (y, price x)
    | .inr x' =>
      let pair := route step price defaultBatch k x'
      (pair.1, price x + pair.2)

/-- The fallback can be arbitrary. Only the unique terminal batch
is evaluated. Its specification is independent of the preceding steps. -/
theorem packed (step : X → Y ⊕ X) (price size : X → Nat) (fallback : Y)
    (target : X → Bool) (evaluate : Y → Bool)
    (terminal : ∀ x y, step x = .inl y → evaluate y = target x)
    (short : ∀ x z, step x = .inr z → size z < size x ∧ target z = target x)
    (N cap : Nat) (budget : ∀ x, size x ≤ N → price x ≤ cap)
    (k : Nat) (x : X) (fits : size x ≤ N) (fuel : size x < k) :
    evaluate (route step price fallback k x).1 = target x ∧
      (route step price fallback k x).2 ≤ k * cap := by
  induction k generalizing x with
  | zero => omega
  | succ k ih =>
    have h := budget x fits
    cases eq : step x with
    | inl y =>
      simp only [route, eq, Nat.succ_mul]
      exact ⟨terminal x y eq, by omega⟩
    | inr z =>
      obtain ⟨lt, same⟩ := short x z eq
      obtain ⟨ok, paid⟩ := ih z (by omega) (by omega)
      simp only [route, eq, Nat.succ_mul]
      exact ⟨ok.trans same, by omega⟩

#print axioms packed
end SingleBatch
