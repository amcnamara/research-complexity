import Mathlib.Algebra.MvPolynomial.SchwartzZippel
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A bounded-degree family of linearly independent polynomials, sampled on a
dense subset of a Cartesian grid and multiplied by one uniform scalar. -/

noncomputable section

namespace SpanSource
open Finset MvPolynomial
open scoped Classical

variable {F I : Type} [Field F] [Fintype I] {d : ℕ}

def mean {X : Type} (G : Finset X) (f : X → ℝ) := (∑ x ∈ G, f x) / G.card

lemma mean_const {X : Type} {G : Finset X} (h : G.Nonempty) (c : ℝ) :
    mean G (fun _ => c) = c := by
  have p : (0:ℝ) < G.card := by exact_mod_cast card_pos.mpr h
  simp only [mean, sum_const, nsmul_eq_mul]
  exact (div_eq_iff p.ne').mpr (mul_comm ..)

def form (P : I → MvPolynomial (Fin d) F) (w : I → F) :=
  ∑ i, C (w i) * P i

lemma form_degree {P : I → MvPolynomial (Fin d) F} {e : ℕ}
    (bound : ∀ i, (P i).totalDegree ≤ e) (w : I → F) :
    (form P w).totalDegree ≤ e := by
  refine totalDegree_finsetSum_le fun i _ => (totalDegree_mul ..).trans ?_
  simpa only [totalDegree_C,zero_add] using (show 0 + (P i).totalDegree ≤ e by simpa using bound i)

theorem gridBound {U : Finset F} {G : Finset (Fin d → F)} {Q : MvPolynomial (Fin d) F}
    (hu : U.Nonempty) (hg : G.Nonempty) (sub : G ⊆ Fintype.piFinset fun _ => U)
    (dense : U.card ^ d ≤ 4 * G.card) (nz : Q ≠ 0) {e : ℕ} (deg : Q.totalDegree ≤ e) :
    mean G (fun v => if eval v Q = 0 then 1 else 0) ≤ 4 * (e:ℝ) / U.card := by
  have pu : 0 < (U.card : ℝ) := by exact_mod_cast card_pos.mpr hu
  have pg : 0 < (G.card : ℝ) := by exact_mod_cast card_pos.mpr hg
  have raw := (NNRat.cast_le (K := ℝ)).mpr (schwartz_zippel_totalDegree nz U)
  push_cast at raw
  have key := (div_le_div_iff₀ (by positivity) pu).mp raw
  have incl := card_le_card (filter_subset_filter (fun v => eval v Q = 0) sub)
  have step : ((G.filter (fun v => eval v Q = 0)).card : ℝ) * U.card ≤
      (Q.totalDegree : ℝ) * (U.card : ℝ) ^ d :=
    le_trans (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr incl) pu.le) key
  have h : (U.card : ℝ)^d ≤ 4 * G.card := by exact_mod_cast dense
  unfold mean
  rw [sum_boole]
  apply (div_le_div_iff₀ pg pu).mpr
  calc
    _ ≤ _ := step
    _ ≤ (e : ℝ) * (4 * G.card) :=
      mul_le_mul (Nat.cast_le.mpr deg) h (by positivity) (by positivity)
    _ = _ := by ring

structure Sign (F : Type) [Field F] where
  val : F → ℝ
  unit : val 0 = 1
  shift : ∀ x y, val (x + y) = val x * val y
  neg : ∃ b, val b = -1

def dot (w x : I → F) := ∑ i, w i * x i

def point (P : I → MvPolynomial (Fin d) F) (v : Fin d → F) (a : F) : I → F :=
  fun i => a * eval v (P i)

theorem dot_point (P : I → MvPolynomial (Fin d) F) (v : Fin d → F) (a : F)
    (w : I → F) : dot w (point P v a) = a * eval v (form P w) := by
  simp only [dot,point,form,map_sum,map_mul,eval_C,mul_sum]
  exact sum_congr rfl (fun i _ => mul_left_comm ..)

lemma cancel {X : Type} [Fintype X] [AddCommGroup X] (f : X → ℝ)
    (flip : ∃ t, ∀ x, f (x+t) = -f x) : mean univ f = 0 := by
  obtain ⟨t,ht⟩ := flip
  have he := Equiv.sum_comp (Equiv.addRight t) f
  change (∑ x, f (x+t)) = _ at he
  simp_rw [ht, sum_neg_distrib] at he
  have h : ∑ x, f x = 0 := by linarith
  simp only [mean,h,zero_div]

variable [Fintype F]

lemma scalarMean (s : Sign F) (c : F) :
    mean univ (fun a => s.val (a*c)) = if c = 0 then 1 else 0 := by
  split
  next h => simp only [h,mul_zero,s.unit, mean_const univ_nonempty]
  next h =>
    apply cancel
    obtain ⟨b,hb⟩ := s.neg
    exact ⟨b/c, fun a => by rw [add_mul,div_mul_cancel₀ _ h,s.shift,hb,mul_neg_one]⟩

lemma uniformMean (s : Sign F) {w : I → F} (nw : w ≠ 0) :
    mean univ (fun x => s.val (dot w x)) = 0 := by
  obtain ⟨i,hi⟩ : ∃ i, w i ≠ 0 := by
    by_contra! h
    exact nw (funext h)
  obtain ⟨b,hb⟩ := s.neg
  let t : I → F := fun j => if i = j then b / w i else 0
  have val : dot w t = b := by
    simp [dot,t, mul_ite, mul_div_cancel₀ b hi]
  apply cancel
  refine ⟨t,fun x => ?_⟩
  have hd : dot w (x+t) = dot w x + dot w t := by
    simp only [dot,Pi.add_apply,mul_add,sum_add_distrib]
  rw [hd,val,s.shift,hb,mul_neg_one]

def sample (G : Finset (Fin d → F)) (P : I → MvPolynomial (Fin d) F)
    (f : (I → F) → ℝ) := mean G (fun v => mean univ (fun a => f (point P v a)))

theorem parityBound (s : Sign F) {U : Finset F} {G : Finset (Fin d → F)}
    (hu : U.Nonempty) (hg : G.Nonempty) (sub : G ⊆ Fintype.piFinset fun _ => U)
    (dense : U.card ^ d ≤ 4 * G.card) {P : I → MvPolynomial (Fin d) F} {e : ℕ}
    (bound : ∀ i, (P i).totalDegree ≤ e) (indep : ∀ w, w ≠ 0 → form P w ≠ 0)
    (w : I → F) :
    |sample G P (fun x => s.val (dot w x)) - mean univ (fun x => s.val (dot w x))| ≤
      4 * (e:ℝ) / U.card := by
  by_cases nw : w = 0
  · simp only [nw,dot,Pi.zero_apply,zero_mul,sum_const_zero,s.unit,
      sample,mean_const univ_nonempty,mean_const hg,sub_self,abs_zero]
    positivity
  rw [uniformMean s nw,sub_zero]
  unfold sample
  simp_rw [dot_point, scalarMean]
  rw [abs_of_nonneg (by unfold mean; positivity)]
  exact gridBound hu hg sub dense (indep w nw) (form_degree bound w)

end SpanSource

#print axioms SpanSource.gridBound
#print axioms SpanSource.parityBound
