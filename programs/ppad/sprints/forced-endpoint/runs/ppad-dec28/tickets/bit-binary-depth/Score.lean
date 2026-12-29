import Adaptive
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Finset.Sort

/-! The time-selection argument in depth.md. All logarithms are natural. -/
namespace BinaryDepth
open HiddenRows Finset Real
noncomputable section

abbrev Times := Finset ℕ

def pop (f : ℕ → ℕ) (A : Times) (t : ℕ) : ℝ :=
  (A.filter fun z => f z = f t).card

def miss (f : ℕ → ℕ) (A B : Times) :=
  A.filter fun t => ∀ z ∈ B, f z ≠ f t

def I (f : ℕ → ℕ) (A : Times) :=
  ∑ t ∈ A, (log A.card - log (pop f A t))

theorem posPop (f : ℕ → ℕ) {A : Times} {t : ℕ} (h : t ∈ A) : 0 < pop f A t := by
  unfold pop
  apply Nat.cast_pos.mpr
  exact card_pos.mpr ⟨t,mem_filter.mpr ⟨h,rfl⟩⟩

theorem ratioSum (f : ℕ → ℕ) (A B : Times) :
    (∑ t ∈ B, pop f A t / pop f B t) = (A.card : ℝ) - (miss f A B).card := by
  classical
  calc
    _ = ∑ t ∈ B, ∑ z ∈ A, if f t = f z then 1 / pop f B z else (0:ℝ) := by
      refine sum_congr rfl ?_
      intro t _
      rw [← sum_filter]
      have h : ∀ z ∈ A.filter (fun z => f t = f z), 1 / pop f B z = 1 / pop f B t := by
        intro z hz
        simp only [pop, (mem_filter.mp hz).2]
      rw [sum_congr rfl h, sum_const, nsmul_eq_mul, mul_one_div]
      simp only [pop, @eq_comm _ (f t)]
    _ = ∑ z ∈ A, (1 - if ∀ t ∈ B, f t ≠ f z then 1 else 0 : ℝ) := by
      rw [sum_comm]
      refine sum_congr rfl ?_
      intro z _
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one_div]
      split
      next h =>
        rw [show B.filter (fun t => f t = f z) = ∅ by
          ext t
          simp only [mem_filter,not_mem_empty,iff_false]
          exact fun ⟨ht,e⟩ => h t ht e]
        simp
      next h =>
        push_neg at h
        obtain ⟨t,ht,e⟩ := h
        have pos : 0 < pop f B z := by simpa only [pop,e] using posPop f ht
        rw [sub_zero]
        exact div_self pos.ne'
    _ = _ := by rw [sum_sub_distrib, ← sum_filter]; simp [miss]

theorem gapLog {x y a m : ℝ} (hx : 0 < x) (hy : 0 < y) (ha : 0 < a) (hm : 0 < m) :
    1 - (a/m)*(x/y) ≤ (log m - log x) - (log a - log y) := by
  have h := Real.log_le_sub_one_of_pos (show 0 < (a/m)*(x/y) by positivity)
  rw [log_mul (by positivity) (by positivity),log_div ha.ne' hm.ne',log_div hx.ne' hy.ne'] at h
  linarith

theorem partBound (f : ℕ → ℕ) {A B : Times} (h : B ⊆ A) :
    (B.card:ℝ) / A.card * (miss f A B).card ≤
      (∑ t ∈ B, (log A.card - log (pop f A t))) - I f B := by
  rcases B.eq_empty_or_nonempty with rfl|ne
  · simp [I]
  have ha : (0:ℝ) < B.card := by exact_mod_cast card_pos.mpr ne
  have hm : (0:ℝ) < A.card := by exact_mod_cast card_pos.mpr (ne.mono h)
  unfold I
  rw [← sum_sub_distrib]
  refine le_trans ?_ (sum_le_sum fun t ht => gapLog (posPop f (h ht)) (posPop f ht) ha hm)
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, mul_one, ← mul_sum, ratioSum]
  apply le_of_eq
  field_simp
  ring

theorem infoSplit (f : ℕ → ℕ) {A B : Times} (h : B ⊆ A) :
    (B.card:ℝ) / A.card * (miss f A B).card ≤ I f A - I f B - I f (A \ B) := by
  have m := partBound f h
  have c := (show (0:ℝ) ≤ _ from le_trans (by positivity) (partBound f (sdiff_subset (s := A) (t := B))))
  have tot : I f A = _ := (sum_sdiff h (f := fun t => log A.card - log (pop f A t))).symm
  linarith

def volume (A : Times) : ℝ := A.card * log A.card

theorem tax {a m : ℝ} (ha : 0 ≤ a) (hm : 0 < m) :
    a * (log m - log a) ≤ m-a := by
  rcases ha.eq_or_lt with e|p
  · rw [← e]; simp [hm.le]
  have h := Real.log_le_sub_one_of_pos (div_pos hm p)
  rw [log_div hm.ne' p.ne'] at h
  refine (mul_le_mul_of_nonneg_left h p.le).trans (le_of_eq ?_)
  field_simp

theorem volumeSplit {A B : Times} (h : B ⊆ A) :
    volume A - volume B - volume (A \ B) ≤ A.card := by
  have eq : ((A \ B).card:ℝ) + B.card = A.card := by exact_mod_cast card_sdiff_add_card_eq_card h
  rcases A.eq_empty_or_nonempty with e|ne
  · subst A
    have : B = ∅ := subset_empty.mp h
    simp [this,volume]
  have pos : (0:ℝ) < A.card := Nat.cast_pos.mpr (card_pos.mpr ne)
  have one := tax (Nat.cast_nonneg B.card) pos
  have two := tax (Nat.cast_nonneg (A \ B).card) pos
  unfold volume
  linarith [congrArg (fun x : ℝ => x * log A.card) eq]

theorem constPart {f g : ℕ → ℕ} {A : Times}
    (same : ∀ u ∈ A, ∀ v ∈ A, g u = g v ↔ f u = f v) :
    I g A = I f A := by
  refine sum_congr rfl ?_
  intro t ht
  have cells : A.filter (fun z => g z = g t) = A.filter (fun z => f z = f t) := by
    ext z
    simp only [mem_filter]
    exact and_congr_right fun hz => same z hz t ht
  simp only [pop,cells]

theorem addBit (f : ℕ → ℕ) (b : ℕ → Bool) (A : Times) :
    I (fun t => 2*f t + (b t).toNat) A ≤ I f A + A.card := by
  let B := A.filter fun t => b t = true
  have sub : B ⊆ A := filter_subset _ _
  let g := fun t => 2*f t + (b t).toNat
  have agree (u v : ℕ) (e : b u = b v) : g u = g v ↔ f u = f v := by
    unfold g
    rw [e]
    omega
  have one : I g B = I f B := constPart (fun u hu v hv =>
    agree u v ((mem_filter.mp hu).2.trans (mem_filter.mp hv).2.symm))
  have no (t : ℕ) (ht : t ∈ A \ B) : b t = false := by
    obtain ⟨h,k⟩ := mem_sdiff.mp ht
    simpa [B,h] using k
  have two : I g (A \ B) = I f (A \ B) := constPart (fun u hu v hv =>
    agree u v ((no _ hu).trans (no _ hv).symm))
  have decomp (s : Times) : I g s = volume s - ∑ t ∈ s, log (pop g s t) := by
    simp [I,volume,sum_sub_distrib]
  have eq : ∀ s : Times, s ⊆ A →
      (∀ t ∈ s, ∀ z ∈ A, g z = g t → z ∈ s) →
      (∑ t ∈ s, log (pop g A t)) = volume s - I g s := by
    intro s h cl
    rw [decomp, sub_sub_cancel]
    refine sum_congr rfl ?_
    intro t ht
    have cell : A.filter (fun z => g z = g t) = s.filter (fun z => g z = g t) := by
      ext z
      simp only [mem_filter]
      exact ⟨fun ⟨hz,hg⟩ => ⟨cl t ht z hz hg,hg⟩,fun ⟨hz,hg⟩ => ⟨h hz,hg⟩⟩
    simp [pop,cell]
  have tag (t z : ℕ) (h : g z = g t) : b z = b t := by
    unfold g at h
    cases hz : b z <;> cases ht : b t <;> simp [hz,ht] at h ⊢ <;> omega
  have e₁ := eq B sub (fun t ht z hz h =>
    mem_filter.mpr ⟨hz,(tag t z h).trans (mem_filter.mp ht).2⟩)
  have e₂ := eq (A \ B) sdiff_subset (fun t ht z hz h =>
    mem_sdiff.mpr ⟨hz,by simp [B,tag t z h,no _ ht]⟩)
  have pos : 0 ≤ I f A - I f B - I f (A \ B) :=
    le_trans (by positivity) (infoSplit f sub)
  change I g A ≤ _
  rw [decomp,← sum_sdiff sub,e₁,e₂,one,two]
  linarith [volumeSplit sub]

def sig (l : Log) (i : ℕ) := fun u => code Q.time i u l

def loss (n : ℕ) (l : Log) (A : Times) :=
  ∑ i ∈ range n, I (sig l i) A

def total (n : ℕ) (l : Log) (A : Times) :=
  (n : ℝ) * volume A - 64 * loss n l A

def score (n : ℕ) (l : Log) (A : Times) := total n l A / A.card

theorem totalEq (n : ℕ) (l : Log) (A : Times) :
    total n l A = score n l A * A.card := by
  rcases A.eq_empty_or_nonempty with e|ne
  · simp [e,total,loss,volume,I]
  have ha : (A.card : ℝ) ≠ 0 := by exact_mod_cast (card_pos.mpr ne).ne'
  exact (div_mul_cancel₀ _ ha).symm

theorem startScore (n : ℕ) {A : Times} (ne : A.Nonempty) :
    score n [] A = (n:ℝ) * log A.card := by
  have h : (A.card : ℝ) ≠ 0 := by exact_mod_cast (card_pos.mpr ne).ne'
  simp [score,total,volume,loss,I,pop,sig,code]
  field_simp
  ring

theorem topScore (n : ℕ) (l : Log) {A : Times} (ne : A.Nonempty) :
    score n l A ≤ (n:ℝ) * log A.card := by
  have h : 0 ≤ loss n l A := by
    refine sum_nonneg fun i _ => sum_nonneg fun t ht => sub_nonneg.mpr ?_
    exact log_le_log (posPop _ ht) (Nat.cast_le.mpr (card_filter_le _ _))
  have p : (0:ℝ) < A.card := Nat.cast_pos.mpr (card_pos.mpr ne)
  rw [score, div_le_iff₀ p]
  unfold total volume
  linarith

theorem singleProbe (n : ℕ) (q : Q) (l : Log) {A : Times} (ne : A.Nonempty) :
    score n l A - 64 ≤ score n (q::l) A := by
  have upper : loss n (q::l) A ≤ loss n l A + (A.card:ℝ) := by
    have rows : ∀ i ∈ range n, I (sig (q::l) i) A ≤ I (sig l i) A +
        if q.row = i then (A.card : ℝ) else 0 := by
      intro i _
      by_cases h : q.row = i
      · have e : sig (q::l) i = fun t => 2 * sig l i t + (q.time t).toNat := by
          funext t
          simp [sig,code,h]
        rw [e, if_pos h]
        exact addBit (sig l i) q.time A
      · have e : sig (q::l) i = sig l i := by funext t; simp [sig,code,h]
        rw [e,if_neg h,add_zero]
    have agg := sum_le_sum rows
    rw [sum_add_distrib, sum_ite_eq] at agg
    unfold loss
    refine agg.trans (add_le_add le_rfl ?_)
    split <;> simp
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < A.card from Nat.cast_pos.mpr (card_pos.mpr ne))
  rw [sub_mul,← totalEq,← totalEq]
  unfold total
  linarith

theorem batchScore (n : ℕ) (qs l : Log) {A : Times} (ne : A.Nonempty) :
    score n l A - 64 * qs.length ≤ score n (qs ++ l) A := by
  induction qs with
  | nil => simp
  | cons q qs ih =>
    rw [List.cons_append,List.length_cons,Nat.cast_add,Nat.cast_one]
    linarith [singleProbe n q (qs ++ l) ne]

def misses (n : ℕ) (l : Log) (A B : Times) : ℕ :=
  ∑ i ∈ range n, (miss (sig l i) A B).card

theorem splitScore (n : ℕ) (l : Log) {A B : Times} (h : B ⊆ A) :
    total n l A - (n:ℝ)*A.card + 64 * ((B.card:ℝ) / A.card) * (misses n l A B : ℝ) ≤
    total n l B + total n l (A \ B) := by
  have bound : (B.card:ℝ) / A.card * (misses n l A B : ℝ) ≤
      loss n l A - loss n l B - loss n l (A \ B) := by
    unfold misses loss
    rw [Nat.cast_sum, mul_sum,← sum_sub_distrib,← sum_sub_distrib]
    exact sum_le_sum fun i _ => infoSplit (sig l i) h
  unfold total
  linarith [mul_le_mul_of_nonneg_left (volumeSplit h) (Nat.cast_nonneg (α := ℝ) n)]

def best (n : ℕ) (l : Log) (A : Times) : Prop :=
  ∀ B ⊆ A, B.Nonempty → score n l B ≤ score n l A

theorem maximize (n : ℕ) (l : Log) {A : Times} (ne : A.Nonempty) :
    ∃ B ⊆ A, B.Nonempty ∧ best n l B ∧ score n l A ≤ score n l B := by
  let S := A.powerset.filter fun B => B.Nonempty
  have incl : ∀ B : Times, B ∈ S ↔ B ⊆ A ∧ B.Nonempty := by
    intro B
    simp [S]
  have top := (incl A).mpr ⟨Subset.rfl,ne⟩
  obtain ⟨B,h,hi⟩ := exists_max_image S (score n l) ⟨A,top⟩
  obtain ⟨sub,ne'⟩ := (incl B).mp h
  exact ⟨B,sub,ne',fun C hc nc => hi C ((incl C).mpr ⟨hc.trans sub,nc⟩),hi A top⟩

theorem bestTotal {n : ℕ} {l : Log} {A B : Times} (opt : best n l A) (sub : B ⊆ A) :
    total n l B ≤ score n l A * B.card := by
  rw [totalEq]
  rcases B.eq_empty_or_nonempty with e|h
  · simp [e]
  exact mul_le_mul_of_nonneg_right (opt B sub h) (Nat.cast_nonneg _)

theorem missBound {n : ℕ} {l : Log} {A B : Times} (opt : best n l A) (sub : B ⊆ A)
    (pos : A.Nonempty) (big : A.card ≤ 2*B.card) :
    32 * misses n l A B ≤ n * A.card := by
  have p : (0:ℝ) < A.card := Nat.cast_pos.mpr (card_pos.mpr pos)
  have a : (A.card:ℝ) ≤ 2*B.card := by exact_mod_cast big
  have b : (1:ℝ)/2 ≤ (B.card:ℝ) / A.card := by rw [le_div_iff₀ p]; linarith
  have c : ((A \ B).card:ℝ) + B.card = A.card := by exact_mod_cast card_sdiff_add_card_eq_card sub
  have t := splitScore n l sub
  rw [totalEq n l A] at t
  have d := mul_le_mul_of_nonneg_right b (Nat.cast_nonneg (α := ℝ) (misses n l A B))
  have h : 32 * (misses n l A B : ℝ) ≤ n * (A.card:ℝ) := by
    linarith [bestTotal opt sub,bestTotal opt (sdiff_subset (s := A) (t := B)),
      congrArg (fun z => score n l A * z) c]
  exact_mod_cast h

theorem remaining {n : ℕ} {l : Log} {A B : Times} (opt : best n l A) (sub : B ⊆ A)
    (ne : B.Nonempty) (big : A.card ≤ 4*B.card) :
    score n l A - 4*n ≤ score n l B := by
  have c : ((A \ B).card:ℝ) + B.card = A.card := by exact_mod_cast card_sdiff_add_card_eq_card sub
  have t := splitScore n l sub
  rw [totalEq n l A,totalEq n l B] at t
  have gain : 0 ≤ 64 * ((B.card:ℝ) / A.card) * (misses n l A B : ℝ) := by positivity
  have a : (A.card:ℝ) ≤ 4*B.card := by exact_mod_cast big
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < B.card from Nat.cast_pos.mpr (card_pos.mpr ne))
  linarith [bestTotal opt (sdiff_subset (s := A) (t := B)),congrArg (fun z => score n l A * z) c,
    mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α := ℝ) n)]

#print axioms missBound
#print axioms remaining
#print axioms batchScore

end
end BinaryDepth
