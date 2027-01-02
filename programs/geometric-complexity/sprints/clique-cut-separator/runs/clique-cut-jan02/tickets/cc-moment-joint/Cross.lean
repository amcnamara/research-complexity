import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CrossHits

-- Real symmetric positive forms, represented as finite sums of outer products.
abbrev Form (ι : Type) := ι → ι → ℝ

inductive Positive {ι : Type} : Form ι → Prop
  | square (v : ι → ℝ) : Positive (fun i j => v i * v j)
  | add {A B : Form ι} : Positive A → Positive B → Positive (A+B)

variable {ι κ : Type}

def tensor (A : Form ι) (B : Form κ) : Form (ι × κ) :=
  fun i j => A i.1 j.1 * B i.2 j.2

infixl:75 " ⊠ " => tensor

theorem tensorPositive {A : Form ι} {B : Form κ} (a : Positive A) (b : Positive B) :
    Positive (A ⊠ B) := by
  induction a with
  | square v =>
    induction b with
    | square w =>
      convert Positive.square (fun i : ι × κ => v i.1 * w i.2) using 1
      funext i j
      simp only [tensor]
      ring
    | @add X Y _ _ hx hy =>
      convert Positive.add hx hy using 1
      funext i j
      simp only [tensor, Pi.add_apply, mul_add]
  | @add X Y _ _ hx hy =>
    convert Positive.add hx hy using 1
    funext i j
    simp only [tensor, Pi.add_apply, add_mul]

-- M is the unweighted form, A the count and G its hit loss.
-- W is an auxiliary positive form for the zero event.
structure Valid (M A G W : Form ι) : Prop where
  zero : Positive W
  rest : Positive (M-W)
  hit : Positive (G-W)
  excess : Positive (A-(M-W))

theorem merge {M A G W : Form ι} {N B H V : Form κ}
    (x : Valid M A G W) (y : Valid N B H V) :
    Valid (M ⊠ N) (A ⊠ N + M ⊠ B)
      (G ⊠ N + M ⊠ H - M ⊠ N + A ⊠ B) (W ⊠ V) := by
  have m : Positive M := by
    simpa only [sub_add_cancel] using Positive.add x.rest x.zero
  have n : Positive N := by
    simpa only [sub_add_cancel] using Positive.add y.rest y.zero
  have b : Positive B := by
    simpa only [sub_add_cancel] using Positive.add y.excess y.rest
  refine ⟨tensorPositive x.zero y.zero, ?_, ?_, ?_⟩
  · convert Positive.add (tensorPositive x.rest n) (tensorPositive x.zero y.rest) using 1
    funext i j
    simp only [tensor, Pi.add_apply, Pi.sub_apply]
    ring
  · convert Positive.add (Positive.add (tensorPositive x.hit n) (tensorPositive m y.hit))
      (Positive.add (tensorPositive x.excess b) (tensorPositive x.rest y.excess)) using 1
    funext i j
    simp only [tensor, Pi.add_apply, Pi.sub_apply]
    ring
  · convert Positive.add (Positive.add (tensorPositive x.excess n) (tensorPositive m y.excess))
      (tensorPositive x.rest y.rest) using 1
    funext i j
    simp only [tensor, Pi.add_apply, Pi.sub_apply]
    ring

-- One coordinate in the ideal vector table of single and double groups.
theorem mixed (i j w v : ℝ) :
    (i+j-i*j)*v - i*v - j*v + w = w - i*j*v := by ring

-- Deviation of a weighted form restricted to at most a fraction z of the copies.
theorem deviation (M u v b d : ℝ) (hm : 0 ≤ M) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hb : v ≤ b) (hd : d ≤ M*(v^2 + 2*u*v)) :
    d ≤ M*(b^2 + 2*u*b) := by
  apply hd.trans
  apply mul_le_mul_of_nonneg_left _ hm
  exact add_le_add (pow_le_pow_left₀ hv hb 2) (mul_le_mul_of_nonneg_left hb (by linarith))

#print axioms tensorPositive
#print axioms merge
#print axioms mixed
#print axioms deviation

end CrossHits
