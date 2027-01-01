import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

namespace RadonWidth

variable {I E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Distinct chords with one endpoint outside the other pair are not parallel. -/
def Chords (p : I → E) : Prop :=
  ∀ i j k l, i ≠ j → k ≠ l → i ≠ k → i ≠ l →
    ∀ a b : ℝ, a • (p i - p j) = b • (p k - p l) → a = 0 ∧ b = 0

/-- There are at least four labels when I is nonempty. -/
def Spare (I : Type*) : Prop :=
  ∀ i j : I, ∃ k l : I, k ≠ l ∧ k ≠ i ∧ k ≠ j ∧ l ≠ i ∧ l ≠ j

variable {p : I → E}

/-- Include both literals per bit. Each product, including a square, is
    affine on the labels, so its differences have linear readouts. -/
theorem literalChords {S : Type*} (b : S → I → ℝ)
    (bit : ∀ s i, b s i = 0 ∨ b s i = 1)
    (dist : ∀ i j, i ≠ j → ∃ s, b s i = 1 ∧ b s j = 0)
    (read : ∀ s t, ∃ f : E →ₗ[ℝ] ℝ,
      ∀ i j, f (p i - p j) = b s i * b t i - b s j * b t j) :
    Chords p := by
  intro i j k l ij kl ik il a c h
  have eq (s t) : a * (b s i * b t i - b s j * b t j) =
      c * (b s k * b t k - b s l * b t l) := by
    obtain ⟨f, hf⟩ := read s t
    simpa only [map_smul, hf, smul_eq_mul] using congrArg f h
  suffices ha : a = 0 by
    obtain ⟨v, vk, vl⟩ := dist k l kl
    have hz := eq v v
    simp [ha, vk, vl] at hz
    exact ⟨ha, hz.symm⟩
  obtain ⟨s, si, sj⟩ := dist i j ij
  obtain ⟨u, ui, uk⟩ := dist i k ik
  obtain ⟨v, vi, vl⟩ := dist i l il
  rcases bit s k with sk | sk
  · simpa [si, sj, sk, vi, vl] using eq s v
  rcases bit s l with sl | sl
  · simpa [si, sj, sl, ui, uk] using eq s u
  simpa [si, sj, sk, sl] using eq s s

private theorem line (allowed : Set ℝ) (sep : Chords p) (room : Spare I) (z : I) (x : I → E)
    (edge : ∀ a b, a ≠ z → b ≠ z → a ≠ b →
      ∃ s ∈ allowed, x a - x b = s • (p a - p b)) :
    ∃ s ∈ allowed, ∃ d : E, ∀ i, i ≠ z → x i = s • p i + d := by
  obtain ⟨a, b, ab, az, _, bz, _⟩ := room z z
  obtain ⟨s, hs, hab⟩ := edge a b az bz ab
  refine ⟨s, hs, x b - s • p b, ?_⟩
  intro c cz
  suffices h : x c - x b = s • (p c - p b) by
    rw [smul_sub] at h
    rw [← sub_add_cancel (x c) (x b), h]
    abel
  by_cases ca : c = a
  · exact ca.symm ▸ hab
  by_cases cb : c = b
  · simp [cb]
  obtain ⟨t, _, hcb⟩ := edge c b cz bz cb
  obtain ⟨r, _, hca⟩ := edge c a cz az ca
  have e : (s - r) • (p a - p b) = (t - r) • (p c - p b) := by
    rw [sub_smul, sub_smul, ← hab, ← hcb]
    apply sub_eq_zero.mp
    calc
      _ = -(x c - x a) + r • (p c - p a) := by simp only [smul_sub]; abel
      _ = 0 := by rw [← hca, neg_add_cancel]
  obtain ⟨sr, tr⟩ := sep a b c b ab cb (Ne.symm ca) ab _ _ e
  rw [← sub_eq_zero.mp sr] at tr
  rw [sub_eq_zero.mp tr] at hcb
  exact hcb

private theorem parallel (sep : Chords p) (room : Spare I) (x : I → I → E)
    (a b : I → ℝ) (d e : I → E)
    (col : ∀ j i, i ≠ j → x i j = a j • p i + d j)
    (row : ∀ i j, j ≠ i → x i j = b i • p j + e i) :
    ∀ j l, a j = a l := by
  intro j l
  by_cases jl : j = l
  · exact congrArg a jl
  obtain ⟨i, k, ik, ij, il, kj, kl⟩ := room j l
  have h : (a j - a l) • (p i - p k) = (b i - b k) • (p j - p l) := by
    calc
      _ = (x i j - x k j) - (x i l - x k l) := by
        rw [col j i ij, col j k kj, col l i il, col l k kl, sub_smul, smul_sub, smul_sub]
        abel
      _ = _ := by
        rw [row i j ij.symm, row k j kj.symm, row i l il.symm, row k l kl.symm,
          sub_smul, smul_sub, smul_sub]
        abel
  exact sub_eq_zero.mp (sep i k j l ik jl ij il _ _ h).1

/-- The same proof works for fractions of edges and arbitrary signed coefficients.
    Values x i i are arbitrary and never used. -/
theorem scalesIn [Nonempty I] (allowed : Set ℝ) (sep : Chords p) (room : Spare I) (x : I → I → E)
    (columns : ∀ j i k, i ≠ j → k ≠ j → i ≠ k →
      ∃ s ∈ allowed, x i j - x k j = s • (p i - p k))
    (rows : ∀ i j l, j ≠ i → l ≠ i → j ≠ l →
      ∃ s ∈ allowed, x i j - x i l = s • (p l - p j)) :
    ∃ a ∈ allowed, ∃ b ∈ allowed, ∃ t : E,
      ∀ i j, i ≠ j → x i j = t + a • p i - b • p j := by
  classical
  choose a ha d hd using fun j => line allowed sep room j (fun i => x i j) (columns j)
  have negRows : ∀ i j l, j ≠ i → l ≠ i → j ≠ l →
      ∃ s ∈ allowed, -x i j - -x i l = s • (p j - p l) := by
    intro i j l ji li jl
    obtain ⟨s, hs, h⟩ := rows i j l ji li jl
    refine ⟨s, hs, ?_⟩
    rw [← neg_sub (p l) (p j), smul_neg, ← h]
    abel
  choose b hb e he using fun i => line allowed sep room i (fun j => -x i j) (negRows i)
  have hr : ∀ i j, j ≠ i → x i j = (-b i) • p j + -e i := by
    intro i j ji
    rw [neg_smul, ← neg_add, ← he i j ji, neg_neg]
  have ca := parallel sep room x a (fun i => -b i) d (fun i => -e i) hd hr
  have cb : ∀ i k, -b i = -b k := parallel sep room (fun i j => x j i) (fun i => -b i) a (fun i => -e i) d hr hd
  let o := Classical.arbitrary I
  have eq : ∀ j i, i ≠ j → d j + b o • p j = -e i - a o • p i := by
    intro j i ij
    have h := (hd j i ij).symm.trans (hr i j ij.symm)
    rw [ca j o, cb i o, neg_smul] at h
    calc
      _ = (a o • p i + d j) + b o • p j - a o • p i := by abel
      _ = _ := by rw [h]; abel
  refine ⟨a o, ha o, b o, hb o, d o + b o • p o, ?_⟩
  intro i j ij
  obtain ⟨k, _, _, kj, ko, _, _⟩ := room j o
  have t := (eq o k ko).trans (eq j k kj).symm
  rw [hd j i ij, ca j o, t]
  abel

/-- Closed segments for a convex summand. -/
theorem commonScales [Nonempty I] (sep : Chords p) (room : Spare I) (x : I → I → E)
    (columns : ∀ j i k, i ≠ j → k ≠ j → i ≠ k →
      ∃ s ∈ Set.Icc (0 : ℝ) 1, x i j - x k j = s • (p i - p k))
    (rows : ∀ i j l, j ≠ i → l ≠ i → j ≠ l →
      ∃ s ∈ Set.Icc (0 : ℝ) 1, x i j - x i l = s • (p l - p j)) :
    ∃ a ∈ Set.Icc (0 : ℝ) 1, ∃ b ∈ Set.Icc (0 : ℝ) 1, ∃ t : E,
      ∀ i j, i ≠ j → x i j = t + a • p i - b • p j := by
  exact scalesIn (Set.Icc (0 : ℝ) 1) sep room x columns rows

/-- Signed slopes of linear pieces on the cones of the difference body. -/
theorem signedScales [Nonempty I] (sep : Chords p) (room : Spare I) (x : I → I → E)
    (columns : ∀ j i k, i ≠ j → k ≠ j → i ≠ k →
      ∃ s : ℝ, x i j - x k j = s • (p i - p k))
    (rows : ∀ i j l, j ≠ i → l ≠ i → j ≠ l →
      ∃ s : ℝ, x i j - x i l = s • (p l - p j)) :
    ∃ a : ℝ, ∃ b : ℝ, ∃ t : E,
      ∀ i j, i ≠ j → x i j = t + a • p i - b • p j := by
  simpa only [Set.mem_univ, true_and] using
    (scalesIn Set.univ sep room x
      (by simpa only [Set.mem_univ, true_and] using columns)
      (by simpa only [Set.mem_univ, true_and] using rows))

/-- The common affine terms cancel when two equal width germs are
    compared at zero and at a positive displacement. -/
theorem slopeBalance {cr cq cc sr sq sc t : ℝ} (ht : 0 < t)
    (base : cr = cc + cq)
    (nearby : cr + t * sr = cc + t * sc + (cq + t * sq)) :
    sr = sc + sq := by
  apply mul_left_cancel₀ ht.ne'
  linarith

/-- On a specified cone, cancellation of the two gaps and an interior
    linear piece force the same difference at a possibly tied boundary ray.
    The two linear slopes are measured at the fixed interior direction. -/
theorem coneValue {r q r' q' dr dq ru qu t : ℝ} (ht : 0 < t)
    (R : r' = r + t * dr) (Q : q' = q + t * dq)
    (balance : r + t * ru - r' = q + t * qu - q') :
    ru - qu = dr - dq := by
  apply mul_left_cancel₀ ht.ne'
  linarith

#print axioms coneValue
#print axioms literalChords
#print axioms commonScales
#print axioms signedScales
#print axioms slopeBalance

end RadonWidth
