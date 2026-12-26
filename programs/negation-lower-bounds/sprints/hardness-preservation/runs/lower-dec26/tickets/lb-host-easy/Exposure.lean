import Std

/-!
Likelihood ratio on one transcript of a fixed-weight experiment.
All fractions are cross-multiplied. Integers avoid a probability library.
-/
namespace Host.Exposure

def fall (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => fall n j * (n-j)

theorem split (n d t : Nat) : fall n (d+t) = fall n d * fall (n-d) t := by
  induction t with
  | zero => simp [fall]
  | succ t ih =>
    rw [← Nat.add_assoc, fall, ih, Nat.mul_assoc, ← Nat.sub_sub]
    rfl

theorem mono {l h : Nat} (e : l ≤ h) (r : Nat) : fall l r ≤ fall h r := by
  induction r with
  | zero => simp [fall]
  | succ r ih => exact Nat.mul_le_mul ih (Nat.sub_le_sub_right e r)

theorem upper (n r : Nat) : fall n r ≤ n^r := by
  induction r with
  | zero => simp [fall]
  | succ r ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_le_mul ih (Nat.sub_le n r)

theorem lower {z n r : Nat} (e : z + r ≤ n) : z^r ≤ fall n r := by
  induction r with
  | zero => simp [fall]
  | succ r ih =>
    rw [Nat.pow_succ, fall]
    exact Nat.mul_le_mul (ih (by omega)) (by omega)

/-- d unobserved planted points, t observed, b observed ones out of q probes.
The free population has M positions, w ones. A is a lower bound on the
remaining population after all probes and all unobserved planted points. -/
theorem transcript {M w k q b d t A : Nat}
    (size : d+t ≤ k) (room : A+q+k ≤ M) (density : M ≤ 8*(w-k)) :
    fall (w-b) d * fall M (d+t) * A^d ≤
      8^t * M^d * fall w (d+t) * fall (M-q) d := by
  have tail : fall (M-d) t ≤ 8^t * fall (w-d) t := by
    calc
      _ ≤ (M-d)^t := upper _ _
      _ ≤ (8*(w-k))^t := Nat.pow_le_pow_left (by omega) _
      _ = 8^t * (w-k)^t := Nat.mul_pow _ _ _
      _ ≤ _ := Nat.mul_le_mul_left _ (lower (by omega))
  have rem : A^d ≤ fall (M-q) d := lower (by omega)
  rw [split M d, split w d]
  calc
    _ ≤ fall w d * (M^d * (8^t * fall (w-d) t)) * fall (M-q) d :=
      Nat.mul_le_mul (Nat.mul_le_mul (mono (Nat.sub_le _ _) _) (Nat.mul_le_mul (upper _ _) tail)) rem
    _ = _ := by ac_rfl

/-- Sum the price over a disjoint list of transcript cells with a common
pointwise cap. The populations can be scaled by different denominators. -/
theorem cells {ι : Type} (p n : ι → Nat) (D B : Nat) (ts : List ι)
    (each : ∀ i ∈ ts, p i * D ≤ B * n i) :
    (ts.map p).sum * D ≤ B * (ts.map n).sum := by
  induction ts with
  | nil => simp
  | cons i ts ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul, Nat.mul_add]
    exact Nat.add_le_add (each i (by simp)) (ih (fun j h => each j (by simp [h])))

#print axioms transcript
#print axioms cells
end Host.Exposure
