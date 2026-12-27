import Forecast

/-! Sum over all phases. A skipped bit that enters a union difference
can be charged by the forecast. Pair only the remaining skipped cases. -/

namespace PartialRead.Paths
open Finset Slack Real
open scoped Classical BigOperators
noncomputable section
variable {I V : Type} [DecidableEq I] {n L s : ℕ} (P : Paths n L s I V)

def toggle (i : I) (x : I → Bool) := fun j => if j = i then !(x j) else x j

lemma twice (i : I) : Function.Involutive (toggle i) := by
  intro x
  funext j
  by_cases hj : j = i <;> simp [toggle,hj]

variable [Fintype I]

theorem skipped_mean (i : I) (S : (I → Bool) → Prop) (dead : ∀ x, S x → ¬ P.live x i)
    (stable : ∀ x, S x → S (toggle i x)) (a b : ℝ) (nonpos : a+b ≤ 0) :
    (𝔼 x, if S x then (if x i = P.answer x i then a else b) else 0) ≤ 0 := by
  let f := fun x => if S x then (if x i = P.answer x i then a else b) else 0
  have eq : (𝔼 x, f (toggle i x)) = 𝔼 x, f x :=
    Fintype.expect_equiv ((twice i).toPerm _) _ _ (fun _ => rfl)
  have both : (𝔼 x, (f x + f (toggle i x))) ≤ 0 := by
    apply expect_le univ_nonempty
    intro x _
    by_cases h : S x
    · obtain ⟨_,out,_⟩ := P.skip x (toggle i x) i (dead x h) (fun j hj => by simp [toggle,hj])
      simp only [f,if_pos h,if_pos (stable x h),← out]
      rw [show toggle i x i = !(x i) by simp [toggle]]
      cases x i <;> cases P.answer x i <;> simp [add_comm b a,nonpos]
    have ht : ¬ S (toggle i x) := fun hh => h (by simpa only [twice i x] using stable _ hh)
    simp [f,h,ht]
  rw [expect_add_distrib,eq] at both
  change (𝔼 x, f x) ≤ 0
  linarith

variable [Fintype V]
theorem rest (F r : ℕ) (i : I) : (𝔼 x, P.residual F r x i) ≤ 0 := by
  convert P.skipped_mean i (fun x => ¬ P.live x i ∧ ¬ P.assigned F r x i)
    (fun _ h => h.1) ?_ 5 (-7) (by norm_num) using 1
  · refine Finset.expect_congr rfl fun x _ => ?_
    simp [residual,gain]
  rintro x ⟨dead,no⟩
  have out : ∀ j, j ≠ i → x j = toggle i x j := fun j hj => by simp [toggle,hj]
  have still := (P.skip x _ i dead out).1
  refine ⟨still,?_⟩
  rintro ⟨v,hv,h⟩
  exact no ⟨v,hv,skip_hit still (fun j hj => (out j hj).symm) h⟩

def penalty (F r : ℕ) (x : I → Bool) : ℝ :=
  ∑ i, if r ∈ (P.H x i).image (· % F) then 5 else 0

omit [Fintype V] in
theorem penalty_sum (F : ℕ) (x : I → Bool) :
    (∑ r ∈ range F, P.penalty F r x) ≤ Fintype.card I * ((s:ℝ)*5) := by
  unfold penalty
  rw [sum_comm]
  suffices h : ∀ i, (∑ r ∈ range F, if r ∈ (P.H x i).image (· % F) then (5:ℝ) else 0) ≤
      (s:ℝ)*5 by
    simpa only [sum_const,card_univ,nsmul_eq_mul] using sum_le_sum (s := univ) fun i _ => h i
  intro i
  rw [← sum_filter,sum_const,nsmul_eq_mul]
  have le : ((range F).filter fun r => r ∈ (P.H x i).image (· % F)).card ≤ s :=
    (card_le_card fun _ hr => (mem_filter.mp hr).2).trans (card_image_le.trans (P.holes x i))
  gcongr

def points (x : I → Bool) := ∑ i, gain (some (P.answer x i)) (x i)

theorem row (k r : ℕ) (hr : r < 2^(n-k)) (x : I → Bool) :
    let F : ℕ := 2^(n-k)
    P.points x ≤ (P.good k x).card * (5:ℝ) + P.penalty F r x + (∑ i, P.residual F r x i) +
      ∑ v ∈ P.grid F r, (P.menu F r v (P.leave x v)).score x := by
  have h := sum_le_sum (s := univ) fun i _ => P.one_index k r hr x i
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,← sum_filter,sum_const,nsmul_eq_mul,
    sum_comm (s := univ) (t := P.grid _ r)] at h
  simpa only [show univ.filter (fun i => i ∈ P.good k x) = P.good k x by ext; simp] using h

theorem phase (k r : ℕ) (hr : r < 2^(n-k)) :
    let F : ℕ := 2^(n-k)
    (𝔼 x, P.points x) ≤ (𝔼 x, (P.good k x).card * (5:ℝ)) + (𝔼 x, P.penalty F r x) +
      (P.grid F r).card * (18 * log (Fintype.card V)) := by
  intro F
  have pos : Nonempty V := ⟨P.root⟩
  have h := expect_le_expect (s := univ) fun x _ => P.row k r hr x
  rw [expect_add_distrib,expect_add_distrib,expect_add_distrib,expect_sum_comm,
    expect_sum_comm] at h
  have res : (∑ i, 𝔼 x, P.residual F r x i) ≤ 0 := sum_nonpos fun i _ => P.rest F r i
  have ex : (∑ v ∈ P.grid F r, 𝔼 x, (P.menu F r v (P.leave x v)).score x) ≤
      (P.grid F r).card * (18 * log (Fintype.card V)) := by
    simpa only [nsmul_eq_mul] using sum_le_card_nsmul (P.grid F r)
      (fun v => 𝔼 x, (P.menu F r v (P.leave x v)).score x)
      (18 * log (Fintype.card V)) (fun v _ => exit_score (P.menu F r v) (fun x => P.leave x v))
  exact h.trans (add_le_add (add_le_of_nonpos_right res) ex)

theorem total (k : ℕ) :
    let F : ℕ := 2^(n-k)
    (F:ℝ) * (𝔼 x, P.points x) ≤
      F * (𝔼 x, (P.good k x).card * (5:ℝ)) + Fintype.card I * ((s:ℝ)*5) +
      Fintype.card V * (18 * log (Fintype.card V)) := by
  intro F
  have h := sum_le_sum (s := range F) fun r hr => P.phase k r (mem_range.mp hr)
  have eq : ∑ r ∈ range F, (P.grid F r).card = Fintype.card V := by
    unfold grid
    rw [sum_card_fiberwise_eq_card_filter,filter_true_of_mem,card_univ]
    exact fun v _ => mem_range.mpr (Nat.mod_lt _ (Nat.two_pow_pos _))
  rw [sum_add_distrib,sum_add_distrib,sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul,card_range,
    ← sum_mul,← Nat.cast_sum,eq,← expect_sum_comm] at h
  exact h.trans (add_le_add_right
    (add_le_add_left (expect_le univ_nonempty (fun x _ => P.penalty_sum F x)) _) _)

#print axioms skipped_mean
#print axioms total
end
end PartialRead.Paths
