import Std

/-!
The two rows at a layer are added. D is a common denominator for their
probabilities. Each signed copy has its own projected contribution at the
layer where its parent starts. Previous parents hit both rows. Projection
and the common per-copy bound B are hypotheses, not inferred from a CNF.
-/
namespace ModularLayers

def total (ts : List (Nat → Int)) (i : Nat) : Int :=
  (ts.map fun f => f i).sum

theorem totalBound (ts : List (Nat → Int)) (i : Nat) (B : Int)
    (h : ∀ f ∈ ts, f i ≤ B) : total ts i ≤ ts.length * B := by
  induction ts with
  | nil => simp [total]
  | cons f ts ih =>
    have hf := h f (by simp)
    have ht := ih (by
      intro g hg
      exact h g (by simp [hg]))
    simp only [total, List.map_cons, List.sum_cons, List.length_cons,
      Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul] at ht ⊢
    omega

theorem oddValue (u : Nat → Int) (D : Int) (r : Nat)
    (h0 : u 0 = 0)
    (step : ∀ i, i < 2*r+1 → u (i+1) + 2*u i = 2*D) :
    3 * u (2*r+1) = 2*D + (4: Int)^r * (4*D) := by
  induction r with
  | zero =>
    have h := step 0 (by decide)
    change u 1 + 2 * u 0 = 2*D at h
    change 3*u 1 = _
    rw [Int.pow_zero, Int.one_mul]
    omega
  | succ r ih =>
    have h := ih (fun i hi => step i (by omega))
    have ha := step (2*r+1) (by omega)
    have hb := step (2*r+2) (by omega)
    change u (2*r+2) + 2*u (2*r+1) = 2*D at ha
    change u (2*r+3) + 2*u (2*r+2) = 2*D at hb
    rw [show 2*(r+1)+1 = 2*r+3 by omega, Int.pow_succ, Int.mul_comm _ (4:Int),
      Int.mul_assoc (4:Int)]
    omega

theorem mass (ts : List (Nat → Int)) (D B : Int) (r : Nat)
    (h0 : total ts 0 = 0)
    (rows : ∀ i, i < 2*r+1 → total ts (i+1) + 2 * total ts i = 2*D)
    (cap : ∀ f ∈ ts, f (2*r+1) ≤ B) :
    2*D + (4: Int)^r * (4*D) ≤ 3 * (ts.length * B) := by
  rw [← oddValue (total ts) D r h0 rows]
  have h := totalBound ts _ B cap
  omega

#print axioms mass
end ModularLayers
