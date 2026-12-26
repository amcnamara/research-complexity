import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Crossover

/-- Ordinal monotonicity of a binary transcript step. The next answer
    is required to be ordered only in the same node of the tree. -/
theorem step (i j b c : ℕ) (ord : i ≤ j) (bit : b ≤ 1)
    (node : i = j → b ≤ c) : 2*i+b ≤ 2*j+c := by
  omega

/-- Both the prefix being recorded and the image representative lie
    in the interval of the source, even for an unattained index. -/
theorem offset (lo hi t z B : ℤ)
    (t0 : lo ≤ t) (t1 : t ≤ hi) (z0 : lo ≤ z) (z1 : z ≤ hi)
    (width : hi - lo ≤ B) : 0 ≤ t - z + B ∧ t - z + B ≤ 2*B := by
  omega

/-- Adding the offset to a family of within-prefix codes recovers
    global injectivity, with no need to know the source interval. -/
theorem recover {Src Image Code : Type}
    (rank : Src → ℤ) (rep : Image → ℤ)
    (send : Src → Image) (record : Src → Code)
    (decodes : ∀ a b, rank a = rank b → send a = send b →
      record a = record b → a = b) (B : ℤ) :
    Function.Injective (fun x =>
      (send x, record x, rank x - rep (send x) + B)) := by
  intro x y eq
  simp only [Prod.mk.injEq] at eq
  obtain ⟨e, r, h⟩ := eq
  exact decodes x y (by rw [e] at h; omega) e r

/-- Telescoping a bounded monotone mean across translated grid
    points. This is the discrete counterpart of the density integral. -/
theorem grid (f : ℕ → ℝ) (n d : ℕ) (lo : ∀ i, 0 ≤ f i) (hi : ∀ i, f i ≤ 1) :
    ∑ i ∈ Finset.range n, (f (i+d) - f i) ≤ (d : ℝ) := by
  have slide (a : ℕ) :
      ∑ i ∈ Finset.range n, (f (i+a+1) - f (i+a)) = f (n+a) - f a := by
    induction n with
    | zero => simp
    | succ k hk =>
      rw [Finset.sum_range_succ, hk, Nat.succ_add]
      linarith
  induction d with
  | zero => simp
  | succ d ih =>
    have e : ∑ i ∈ Finset.range n, (f (i + d.succ) - f i) =
        ∑ i ∈ Finset.range n, (f (i+d+1) - f (i+d)) +
          ∑ i ∈ Finset.range n, (f (i+d) - f i) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl ?_
      intro i _
      rw [Nat.add_succ]
      linarith
    rw [e, slide, Nat.cast_succ]
    linarith [lo d, hi (n+d)]

#print axioms step
#print axioms offset
#print axioms recover
#print axioms grid

end Crossover
