import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scores are visited backwards in steps of d. No fixed set of permitted
transcripts across columns is assumed. The local proof counts strict
increases of running maxima, without selecting disjoint score intervals.
-/

namespace TranscriptGrid
open Finset

variable (b : ℕ → ℕ → ℕ) (R W : ℕ)

/-- Largest entry plus its own time seen so far in a row. -/
def peak (i : ℕ) : ℕ → ℕ
  | 0 => b i 0
  | t+1 => max (peak i t) (b i (t+1) + (t+1))

lemma seen (i t u : ℕ) (h : u ≤ t) : b i u + u ≤ peak b i t := by
  induction t with
  | zero => obtain rfl := Nat.eq_zero_of_le_zero h; simp [peak]
  | succ t ih =>
    rw [peak]
    rcases Nat.eq_or_lt_of_le h with e|l
    · rw [e]
      exact le_max_right _ _
    · exact (ih (Nat.le_of_lt_succ l)).trans (le_max_left _ _)

lemma bounded (i M : ℕ) (cap : ∀ t, t ≤ W → b i t < M) (t : ℕ) (ht : t ≤ W) :
    peak b i t < M + t := by
  induction t with
  | zero => simpa [peak] using cap 0 ht
  | succ t ih =>
    rw [peak, max_lt_iff]
    have := ih (by omega)
    have := cap (t+1) ht
    constructor <;> omega

def changed (t : ℕ) :=
  (range R).filter (fun i => peak b i t < peak b i (t+1))

variable (rise : ∀ i t, i+1 < R → t < W → b i (t+1) < b (i+1) t)
include rise

lemma across (i a t : ℕ) (hi : i+a < R) (ht : t+a ≤ W) :
    b i (t+a) + a ≤ b (i+a) t := by
  induction a generalizing t with
  | zero => simp
  | succ a ih =>
    have prev := ih (t+1) (by omega) (by omega)
    have step := rise (i+a) t (by omega) (by omega)
    rw [show t+1+a = t+(a+1) by omega] at prev
    rw [← Nat.add_assoc i a 1]
    omega

lemma earlier (t i j : ℕ) (ht : R ≤ t) (hw : t < W)
    (lt : i < j) (hj : j < R) (eq : b i (t+1) = b j (t+1)) :
    peak b j (t+1) ≤ peak b j t := by
  let a := j-i
  let u := t+1-a
  have ut : u ≤ t := by unfold u a; omega
  have ua : u+a = t+1 := by unfold u a; omega
  have ia : i+a = j := by unfold a; omega
  have h := across b R W rise i a u (by omega) (by omega)
  rw [ua, ia, eq] at h
  have v := seen b j t u ut
  rw [peak, max_le_iff]
  exact ⟨le_rfl, by omega⟩

lemma distinct (t : ℕ) (ht : R ≤ t) (hw : t < W) :
    (changed b R t).card ≤ ((range R).image (fun i => b i (t+1))).card := by
  have inj : Set.InjOn (fun i => b i (t+1)) ↑(changed b R t) := by
    intro i hi j hj eq
    obtain ⟨ii, ri⟩ := mem_filter.mp hi
    obtain ⟨jj, rj⟩ := mem_filter.mp hj
    rcases lt_trichotomy i j with lt | e | gt
    · exact False.elim (not_le_of_gt rj (earlier b R W rise t i j ht hw lt (mem_range.mp jj) eq))
    · exact e
    · exact False.elim (not_le_of_gt ri (earlier b R W rise t j i ht hw gt (mem_range.mp ii) eq.symm))
  rw [← card_image_of_injOn inj]
  exact card_le_card (image_subset_image (filter_subset _ _))

omit rise in
lemma sum_step (t : ℕ) (down : ∀ i, i < R → b i (t+1) ≤ b i t) :
    ∑ i ∈ range R, peak b i (t+1) ≤
    (∑ i ∈ range R, peak b i t) + (changed b R t).card := by
  calc
    _ ≤ ∑ i ∈ range R, (peak b i t + if peak b i t < peak b i (t+1) then 1 else 0) := by
      apply sum_le_sum
      intro i hi
      have h := down i (mem_range.mp hi)
      have a := seen b i t t le_rfl
      rw [peak]
      split <;> omega
    _ = _ := by rw [sum_add_distrib, ← sum_filter]; simp [changed]

lemma budget (m : ℕ)
    (down : ∀ i t, i < R → t < W → b i (t+1) ≤ b i t)
    (few : ∀ t, t ≤ W → ((range R).image (fun i => b i t)).card ≤ m)
    (u : ℕ) (room : R+u ≤ W) :
    ∑ i ∈ range R, peak b i (R+u) ≤ (∑ i ∈ range R, peak b i R) + u*m := by
  induction u with
  | zero => simp
  | succ u ih =>
    have hw : R+u < W := by omega
    have step := sum_step b R (R+u) (fun i hi => down i _ hi hw)
    have count := (distinct b R W rise (R+u) (by omega) hw).trans (few _ (by omega))
    have lim := ih (by omega)
    rw [Nat.succ_mul, ← Nat.add_assoc R u 1]
    omega

omit rise in
/-- Under the fiber and monotonicity hypotheses, some adjacent stages
fail strict increase at a common one-step score shift. -/
theorem stalled (m M : ℕ) (mp : 0 < m) (hR : R = 2*m) (hW : W = R+2*M)
    (cap : ∀ i t, i < R → t ≤ W → b i t < M)
    (down : ∀ i t, i < R → t < W → b i (t+1) ≤ b i t)
    (few : ∀ t, t ≤ W → ((range R).image (fun i => b i t)).card ≤ m) :
    ∃ i t, i+1 < R ∧ t < W ∧ b (i+1) t ≤ b i (t+1) := by
  by_contra no
  have rise : ∀ i t, i+1 < R → t < W → b i (t+1) < b (i+1) t := by
    intro i t hi ht
    exact lt_of_not_ge (fun e => no ⟨i, t, hi, ht, e⟩)
  have endcost := budget b R W rise m down few (2*M) (by omega)
  rw [← hW] at endcost
  have initial : ∑ i ∈ range R, peak b i R < R * (M + R) := by
    calc
      _ < ∑ _i ∈ range R, (M + R) := by
        apply sum_lt_sum_of_nonempty
        · exact ⟨0, mem_range.mpr (by omega)⟩
        · intro i hi
          exact bounded b W i M (fun t => cap i t (mem_range.mp hi)) R (by omega)
      _ = _ := by simp
  have last : R*W ≤ ∑ i ∈ range R, peak b i W := by
    calc
      _ = ∑ _i ∈ range R, W := by simp
      _ ≤ _ := by
        apply sum_le_sum
        intro i _
        exact (Nat.le_add_left _ _).trans (seen b i W W le_rfl)
  have balance : R*W = R*(M+R) + 2*M*m := by rw [hW, hR]; ring
  omega

#print axioms stalled
omit rise

/-- Tails scaled by R times a common denominator D. The quantile at
reverse time t in row i is the last a attaining (R-i)*D. -/
structure Tails (m R M W D : ℕ) where
  f : ℕ → ℕ → ℕ → ℕ
  values : ℕ → Finset ℕ
  mass : ∀ i t, i < R → t ≤ W → f i t 0 = R * D
  stop : ∀ i t, i < R → t ≤ W → f i t M = 0
  smaller : ∀ i t a, i < R → t < W → f i (t+1) a ≤ f i t a
  atom : ∀ i t a, i < R → t ≤ W → f i t (a+1) < f i t a → a ∈ values t
  few : ∀ t, t ≤ W → (values t).card ≤ m

namespace Tails
variable {R W m M D : ℕ} (p : Tails m R M W D)
def candidates (i t : ℕ) :=
  (range (M+1)).filter (fun a => (R-i)*D ≤ p.f i t a)
noncomputable def q (i t : ℕ) :=
  if h : (p.candidates i t).Nonempty then (p.candidates i t).max' h else 0

lemma criteria {i t : ℕ} (hi : i < R) (ht : t ≤ W) :
    p.q i t ≤ M ∧ (R-i)*D ≤ p.f i t (p.q i t) ∧
    ∀ a, a ≤ M → (R-i)*D ≤ p.f i t a → a ≤ p.q i t := by
  have ne : (p.candidates i t).Nonempty := by
    refine ⟨0, mem_filter.mpr ⟨by simp, ?_⟩⟩
    rw [p.mass i t hi ht]
    exact Nat.mul_le_mul_right D (Nat.sub_le _ _)
  rw [q, dif_pos ne]
  obtain ⟨e, v⟩ := mem_filter.mp (max'_mem _ ne)
  exact ⟨Nat.le_of_lt_succ (mem_range.mp e), v, fun a ha hg =>
    le_max' _ a (mem_filter.mpr ⟨mem_range.mpr (by omega), hg⟩)⟩

lemma cap {i t : ℕ} (pos : 0 < D) (hi : i < R) (ht : t ≤ W) :
    p.q i t < M := by
  obtain ⟨e,v,_⟩ := p.criteria hi ht
  have : 0 < (R-i)*D := Nat.mul_pos (by omega) pos
  by_contra no
  rw [show p.q i t = M by omega, p.stop i t hi ht] at v
  omega

lemma attained {i t : ℕ} (pos : 0 < D) (hi : i < R) (ht : t ≤ W) :
    p.q i t ∈ p.values t := by
  obtain ⟨_,v,top⟩ := p.criteria hi ht
  apply p.atom i t _ hi ht
  by_contra no
  have := top _ (p.cap pos hi ht) (v.trans (le_of_not_gt no))
  omega

theorem gap (mp : 0 < m) (pos : 0 < D) (hR : R = 2*m) (hW : W = R + 2*M) :
    ∃ i t a, i+1 < R ∧ t < W ∧ a < M ∧
      p.f (i+1) t (a+1) + D < p.f i (t+1) a := by
  have down : ∀ i t, i < R → t < W → p.q i (t+1) ≤ p.q i t := by
    intro i t hi ht
    obtain ⟨e,v,_⟩ := p.criteria (i:=i) (t:=t+1) hi ht
    exact (p.criteria hi ht.le).2.2 _ e (v.trans (p.smaller i t _ hi ht))
  have few : ∀ t, t ≤ W → ((range R).image (fun i => p.q i t)).card ≤ m := by
    intro t ht
    apply le_trans _ (p.few t ht)
    apply card_le_card
    intro a ha
    obtain ⟨i, hi, rfl⟩ := mem_image.mp ha
    exact p.attained pos (mem_range.mp hi) ht
  obtain ⟨i,t,hi,ht,e⟩ :=
    stalled p.q R W m M mp hR hW (fun _ _ => p.cap pos) down few
  have hc := p.cap (i:=i) (t:=t+1) pos (by omega) ht
  have reach := (p.criteria (i:=i) (t:=t+1) (by omega) ht).2.1
  have below : p.f (i+1) t (p.q i (t+1)+1) < (R-(i+1))*D := by
    by_contra no
    have := (p.criteria hi ht.le).2.2 _ hc (le_of_not_gt no)
    omega
  refine ⟨i,t,p.q i (t+1),hi,ht,hc,?_⟩
  rw [show R-i = R-(i+1)+1 by omega, Nat.add_mul, Nat.one_mul] at reach
  omega

#print axioms gap
end Tails
end TranscriptGrid
