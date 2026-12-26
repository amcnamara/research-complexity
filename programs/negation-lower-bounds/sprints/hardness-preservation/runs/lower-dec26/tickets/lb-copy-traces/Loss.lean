import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Each label names a different target gate and an allowed substitution dropping it.
   The event of a signal is the finite set of labels dropping that signal. -/
namespace TraceLoss
open Finset

variable {X V P : Type} [Fintype X] [DecidableEq X] [DecidableEq V] [Fintype P]

def shortSets (Q : Finset V) (k : ℕ) : Finset (Finset V) :=
  Q.powerset.filter fun u => u.card ≤ k

theorem shortCount (Q : Finset V) (k : ℕ) :
    (shortSets Q k).card ≤ (Q.card + 1) ^ k := by
  induction k with
  | zero =>
    have sub : shortSets Q 0 ⊆ {∅} := by
      intro u hu
      simpa using (mem_filter.mp hu).2
    simpa using card_le_card sub
  | succ k ih =>
    let more (v : V) := (shortSets Q k).image (fun u => insert v u)
    have sub : shortSets Q (k + 1) ⊆ Q.biUnion more ∪ shortSets Q k := by
      intro u hu
      obtain ⟨uQ, h⟩ := mem_filter.mp hu
      by_cases small : u.card ≤ k
      · exact mem_union_right _ (mem_filter.mpr ⟨uQ, small⟩)
      have up : 0 < u.card := by omega
      obtain ⟨v, hv⟩ := card_pos.mp up
      refine mem_union_left _ (mem_biUnion.mpr ⟨v, mem_powerset.mp uQ hv, ?_⟩)
      apply mem_image.mpr
      refine ⟨u.erase v, mem_filter.mpr ⟨mem_powerset.mpr
        ((erase_subset _ _).trans (mem_powerset.mp uQ)), ?_⟩, insert_erase hv⟩
      rw [card_erase_of_mem hv]
      omega
    have h := card_biUnion_le_card_mul Q more ((Q.card + 1)^k)
      (fun _ _ => card_image_le.trans ih)
    apply (card_le_card sub).trans
    apply (card_union_le _ _).trans
    rw [pow_succ', add_mul, one_mul]
    exact Nat.add_le_add h ih

def marked {ι : Type} (E : ι → Finset X) (S : Finset ι) (a : X) :=
  S.filter (fun v => a ∈ E v)

theorem total {ι : Type} (E : ι → Finset X) (S : Finset ι) :
    ∑ a, (marked E S a).card = ∑ v ∈ S, (E v).card := by
  unfold marked
  simp_rw [card_filter]
  rw [sum_comm]
  simp

/-- The locality premise holds for all gates since the starting values are fixed
and the input values only decrease. It also holds for fixed sources. -/
structure Step (X V P : Type) [Fintype X] [DecidableEq X] [DecidableEq V] [Fintype P] where
  input : Finset V
  src : P → V
  dst : P → V
  rank : V → ℕ
  down : ∀ e, rank (src e) < rank (dst e)
  event : V → Finset X
  localRule : ∀ v, v ∉ input → ∀ a b : X,
    (∀ e, dst e = v → (a ∈ event (src e) ↔ b ∈ event (src e))) →
    (a ∈ event v ↔ b ∈ event v)
  target : X → V
  distinct : Function.Injective target
  hit : ∀ a, a ∈ event (target a)
  paid : ∀ a b, a ∈ event (target b) → ∃ e, dst e = target b ∧ a ∈ event (src e)

namespace Step

variable (C : Step X V P)

def pins (a : X) := marked (C.event ∘ C.src) univ a

def hits (a : X) := marked (C.event ∘ C.target) univ a

def common {ι : Type} [Fintype ι] (f : ι → V) (H : ℕ) :=
  univ.filter fun i => H < (C.event (f i)).card

def boundary (H : ℕ) : Finset V :=
  (C.input ∪ (C.common C.src H).image C.dst).filter fun v => (C.event v).card ≤ H

def record (H : ℕ) := marked C.event (C.boundary H)

theorem hitBound (a : X) : (C.hits a).card ≤ (C.pins a).card := by
  have sub : (C.hits a).image C.target ⊆ (C.pins a).image C.dst := by
    intro v hv
    obtain ⟨b, hb, rfl⟩ := mem_image.mp hv
    obtain ⟨e, he, he'⟩ := C.paid a b (mem_filter.mp hb).2
    exact mem_image.mpr ⟨e, mem_filter.mpr ⟨mem_univ _, he'⟩, he⟩
  rw [← card_image_of_injective (C.hits a) C.distinct]
  exact (card_le_card sub).trans card_image_le

/-- Equality at the boundary implies equality everywhere below the frequency cutoff. -/
theorem recover {a b : X} {H : ℕ} (eq : C.record H a = C.record H b)
    (v : V) (rare : (C.event v).card ≤ H) : a ∈ C.event v ↔ b ∈ C.event v := by
  suffices ∀ n w, C.rank w < n → (C.event w).card ≤ H →
      (a ∈ C.event w ↔ b ∈ C.event w) from this _ v (Nat.lt_succ_self _) rare
  intro n
  induction n with
  | zero => intro w hw; omega
  | succ n ih =>
    intro w hw small
    by_cases cut : w ∈ C.input ∪ (C.common C.src H).image C.dst
    · have h : w ∈ C.boundary H := mem_filter.mpr ⟨cut, small⟩
      have e : w ∈ C.record H a ↔ w ∈ C.record H b := by rw [eq]
      simpa only [record, marked, mem_filter, h, true_and] using e
    refine C.localRule w (fun h => cut (mem_union_left _ h)) a b ?_
    intro e dst
    have low := C.down e
    rw [dst] at low
    apply ih _ (by omega)
    by_contra! big
    exact cut (mem_union_right _ (mem_image.mpr
      ⟨e, mem_filter.mpr ⟨mem_univ _, big⟩, dst⟩))

#print axioms shortCount
#print axioms recover
#print axioms hitBound

variable {W H r L : ℕ}

theorem shortLabels (budget : ∀ a, (C.pins a).card ≤ W) (k : ℕ) :
    (univ.filter fun a => (C.event (C.target a)).card ≤ H ∧
      (C.record H a).card ≤ k).card ≤ W * (shortSets (C.boundary H) k).card := by
  refine card_le_mul_card_image_of_maps_to (f := C.record H) ?_ _ ?_
  · intro a ha
    exact mem_filter.mpr ⟨mem_powerset.mpr (filter_subset _ _), (mem_filter.mp ha).2.2⟩
  intro u _
  by_cases ex : ∃ a, C.record H a = u
  · obtain ⟨a, rfl⟩ := ex
    apply le_trans _ ((C.hitBound a).trans (budget a))
    apply card_le_card
    intro b hb
    obtain ⟨hb, eq⟩ := mem_filter.mp hb
    exact mem_filter.mpr ⟨mem_univ _, (C.recover eq _ (mem_filter.mp hb).2.1).mp (C.hit b)⟩
  · have none : ∀ b, C.record H b ≠ u := by simpa using ex
    simp [none]

theorem commonBound {ι : Type} [Fintype ι] (f : ι → V)
    (budget : ∀ a, (marked (C.event ∘ f) univ a).card ≤ W)
    (size : Fintype.card X = 2^r * H) (pos : 0 < H) :
    (C.common f H).card ≤ 2^r * W := by
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    H * (C.common f H).card = ∑ _i ∈ C.common f H, H := by
      simp [mul_comm]
    _ ≤ ∑ i ∈ C.common f H, (C.event (f i)).card :=
      sum_le_sum fun i hi => Nat.le_of_lt (mem_filter.mp hi).2
    _ ≤ ∑ i, ((C.event ∘ f) i).card :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => Nat.zero_le _
    _ = ∑ a, (marked (C.event ∘ f) univ a).card := (total _ _).symm
    _ ≤ Fintype.card X * W := by
      simpa using sum_le_card_nsmul univ
        (fun a => (marked (C.event ∘ f) univ a).card) W (fun a _ => budget a)
    _ = H * (2^r * W) := by rw [size]; ring

theorem boundaryBound (H : ℕ) :
    (C.boundary H).card ≤ C.input.card + (C.common C.src H).card :=
  (card_filter_le _ _).trans ((card_union_le _ _).trans (Nat.add_le_add_left card_image_le _))

/-- Integer form of (4). All frequencies use one label space with H = N / 2^r. -/
theorem atScale (budget : ∀ a, (C.pins a).card ≤ W)
    (size : Fintype.card X = 2^r * H) (pos : 0 < H) (rp : 0 < r)
    (room : 2 * ((2^r + 2^L) * W) ≤ Fintype.card X)
    (code : (C.boundary H).card + 1 ≤ 2^(4*r)) :
    Fintype.card X * L ≤ 8 * r * (H * (C.boundary H).card) := by
  let ok (a : X) := (C.event (C.target a)).card ≤ H ∧
    (C.record H a).card ≤ L / (4*r)
  let long := univ.filter (fun a => L < (C.record H a).card * (4*r))
  have pr : 0 < 4*r := by omega
  have few : (univ.filter ok).card ≤ W * 2^L := by
    apply (C.shortLabels (H := H) budget _).trans
    apply Nat.mul_le_mul_left
    apply (shortCount _ _).trans
    apply (Nat.pow_le_pow_left code _).trans
    rw [← pow_mul, mul_comm (4*r)]
    exact Nat.pow_le_pow_right (by decide) (Nat.div_mul_le_self _ _)
  have com := C.commonBound C.target
    (W := W) (fun a => (C.hitBound a).trans (budget a)) size pos
  have cover : (univ : Finset X) ⊆ C.common C.target H ∪ univ.filter ok ∪ long := by
    intro a ha
    by_cases big : H < (C.event (C.target a)).card
    · exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨ha, big⟩))
    by_cases far : L < (C.record H a).card * (4*r)
    · exact mem_union_right _ (mem_filter.mpr ⟨ha, far⟩)
    exact mem_union_left _ (mem_union_right _ (mem_filter.mpr
      ⟨ha, le_of_not_gt big, (Nat.le_div_iff_mul_le pr).mpr (le_of_not_gt far)⟩))
  have many : Fintype.card X ≤ 2 * long.card := by
    have z := (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add_right (card_union_le _ _) _))
    rw [card_univ] at z
    rw [add_mul, mul_comm (2^L)] at room
    omega
  have cost : long.card * L ≤ ((C.boundary H).card * H) * (4*r) := by
    calc
      long.card * L = ∑ _a ∈ long, L := by simp
      _ ≤ ∑ a ∈ long, (C.record H a).card * (4*r) :=
        sum_le_sum fun _ ha => Nat.le_of_lt (mem_filter.mp ha).2
      _ ≤ ∑ a, (C.record H a).card * (4*r) :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => Nat.zero_le _
      _ = (∑ v ∈ C.boundary H, (C.event v).card) * (4*r) := by
        rw [← sum_mul, ← total C.event (C.boundary H)]
        rfl
      _ ≤ _ := Nat.mul_le_mul_right _ (by
        simpa using sum_le_card_nsmul (C.boundary H) (fun v => (C.event v).card) H
          (fun v hv => (mem_filter.mp hv).2))
  calc
    Fintype.card X * L ≤ 2 * (long.card * L) := by
      rw [← mul_assoc]; exact Nat.mul_le_mul_right _ many
    _ ≤ 2 * ((C.boundary H).card * H * (4*r)) := Nat.mul_le_mul_left _ cost
    _ = _ := by ring

#print axioms atScale

private theorem geom (n : ℕ) : ∑ i ∈ range n, 2^i ≤ (2:ℕ)^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, pow_succ]; omega

theorem geomTail (n c : ℕ) :
    (∑ i ∈ range n, if 2^i < c then 2^i else 0) ≤ 2*c := by
  induction n with
  | zero => simp
  | succ n ih =>
    by_cases big : 2^n < c
    · have h := (sum_le_sum (s := range (n+1)) (f := fun i => if 2^i < c then 2^i else 0)
        (g := fun i => 2^i) (fun i _ => by split <;> omega)).trans (geom (n+1))
      rw [pow_succ] at h
      omega
    rw [sum_range_succ, ite_eq_right big, add_zero]
    exact ih

def weight (n : ℕ) := 2^n * (C.boundary (2^n)).card

/-- Upper bound in (5), before reversing the exponent and restricting the sum. -/
theorem charge (budget : ∀ a, (C.pins a).card ≤ W) (M : ℕ) :
    ∑ n ∈ range M, C.weight n ≤ 2^M * C.input.card + 2 * (Fintype.card X * W) := by
  have allPins : ∑ e, (C.event (C.src e)).card ≤ Fintype.card X * W := by
    change ∑ e, ((C.event ∘ C.src) e).card ≤ _
    rw [← total]
    simpa [pins] using sum_le_card_nsmul univ (fun a => (C.pins a).card) W (fun a _ => budget a)
  have bound (n : ℕ) : C.weight n ≤ 2^n * C.input.card +
      ∑ e, if 2^n < (C.event (C.src e)).card then 2^n else 0 := by
    apply (Nat.mul_le_mul_left _ (C.boundaryBound (2^n))).trans
    rw [mul_add]
    apply Nat.add_le_add_left
    rw [common, card_filter, mul_sum]
    simp
  apply (sum_le_sum fun i _ => bound i).trans
  rw [sum_add_distrib, ← sum_mul, sum_comm]
  refine Nat.add_le_add (Nat.mul_le_mul_right _ (geom M)) ?_
  apply le_trans _ (Nat.mul_le_mul_left 2 allPins)
  rw [mul_sum]
  exact sum_le_sum fun e _ => geomTail M _

theorem reverseCharge (budget : ∀ a, (C.pins a).card ≤ W) (M a b : ℕ)
    (lo : 0 < a) (hi : b ≤ M) :
    ∑ r ∈ Ico a b, C.weight (M - r) ≤ 2^M * C.input.card + 2 * (Fintype.card X * W) := by
  have inj : Set.InjOn (fun r => M - r) (↑(Ico a b) : Set ℕ) := by
    intro r hr s hs eq
    have ur := (mem_Ico.mp hr).2
    have us := (mem_Ico.mp hs).2
    dsimp at eq
    omega
  have sub : (Ico a b).image (fun r => M - r) ⊆ range M := by
    intro n hn
    obtain ⟨r, hr, rfl⟩ := mem_image.mp hn
    have h := mem_Ico.mp hr
    exact mem_range.mpr (by omega)
  rw [← sum_image inj]
  exact (sum_le_sum_of_subset_of_nonneg sub fun _ _ _ => Nat.zero_le _).trans (C.charge budget M)

#print axioms reverseCharge

/-- Sum the lower bound over complete dyadic intervals without using division. -/
theorem bands (f : ℕ → ℕ) (B j k : ℕ)
    (h : ∀ r ∈ Ico (2^j) (2^(j+k)), B ≤ 8*r * f r) :
    k * B ≤ 16 * ∑ r ∈ Ico (2^j) (2^(j+k)), f r := by
  induction k with
  | zero => simp
  | succ k ih =>
    let n := 2^(j+k)
    have up : 2^j ≤ n := Nat.pow_le_pow_right (by decide) (by omega)
    have pos : 0 < n := Nat.pow_pos (by decide)
    have eq : 2^(j+k.succ) = n*2 := pow_succ _ _
    rw [eq] at h ⊢
    have first : k * B ≤ 16 * ∑ r ∈ Ico (2^j) n, f r := by
      refine ih ?_
      intro i hi
      have hi' : 2^j ≤ i ∧ i < n := mem_Ico.mp hi
      exact h i (mem_Ico.mpr (by omega))
    have next : B ≤ 16 * ∑ r ∈ Ico n (n*2), f r := by
      apply Nat.le_of_mul_le_mul_left _ pos
      calc
        n * B = ∑ _r ∈ Ico n (n*2), B := by
          simp [show n*2-n = n by omega]
        _ ≤ ∑ r ∈ Ico n (n*2), (n*16) * f r := by
          apply sum_le_sum
          intro r hr
          have t := mem_Ico.mp hr
          exact (h r (mem_Ico.mpr (by omega))).trans (Nat.mul_le_mul_right _ (by omega))
        _ = n * (16 * ∑ r ∈ Ico n (n*2), f r) := by rw [← mul_sum, mul_assoc]
    rw [← sum_Ico_consecutive f up (show n ≤ n*2 by omega), mul_add, Nat.succ_mul]
    exact Nat.add_le_add first next

private theorem twice (d : ℕ) : 2*d ≤ 2^d := by
  induction d with
  | zero => simp
  | succ d ih =>
    by_cases z : d = 0
    · subst d; decide
    rw [pow_succ]; omega

theorem calibrated (budget : ∀ a, (C.pins a).card ≤ W)
    {d : ℕ} (dim : L = 2^(d+d))
    (size : Fintype.card X = 2^(4*L)) (small : C.input.card + W ≤ 2^(4*d))
    {r : ℕ} (hr : r ∈ Ico (2^d) L) :
    Fintype.card X * L ≤ 8 * r * C.weight (4*L-r) := by
  have rr := mem_Ico.mp hr
  have p : 0 < 2^d := Nat.pow_pos (by decide)
  have td := twice d
  have rd : 2*d ≤ r := by omega
  have four : 4*d ≤ L := by
    rw [dim]
    have := twice (d+d)
    omega
  have num : Fintype.card X = 2^r * 2^(4*L-r) := by
    rw [size, ← pow_add, Nat.add_sub_of_le (by omega : r ≤ 4*L)]
  have hp : 0 < 2^(4*L-r) := Nat.pow_pos (by decide)
  apply C.atScale budget num hp (by omega)
  · rw [size]
    have rl : 2^r ≤ 2^L := Nat.pow_le_pow_right (by decide) (by omega)
    calc
      2 * ((2^r + 2^L) * W) ≤ 2 * ((2^L + 2^L) * 2^(4*d)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul (Nat.add_le_add_right rl _) (by omega))
      _ = 2^(L + 4*d + 2) := by rw [pow_add, pow_add]; ring
      _ ≤ 2^(4*L) := Nat.pow_le_pow_right (by decide) (by omega)
  · have count := (C.boundaryBound _).trans (Nat.add_le_add_left
      (C.commonBound C.src (W := W) budget num hp) _)
    have rp : 1 ≤ 2^r := Nat.pow_pos (by decide)
    have one : 1 ≤ 2^(r+4*d) := Nat.pow_pos (by decide)
    calc
      (C.boundary (2^(4*L-r))).card + 1 ≤ 2^r * (C.input.card + W) + 1 := by
        rw [mul_add]
        have h : C.input.card ≤ 2^r * C.input.card := by
          simpa using Nat.mul_le_mul_right C.input.card rp
        omega
      _ ≤ 2^(r+4*d) + 1 := by
        rw [pow_add]
        exact Nat.add_le_add_right (Nat.mul_le_mul_left _ small) _
      _ ≤ 2^(r+4*d+1) := by rw [pow_succ]; omega
      _ ≤ 2^(4*r) := Nat.pow_le_pow_right (by decide) (by omega)

/-- (1), conditional on the selected targets and their falling signals. -/
theorem oneStep (budget : ∀ a, (C.pins a).card ≤ W)
    {d : ℕ} (dim : L = 2^(d+d)) (size : Fintype.card X = 2^(4*L)) :
    d*L ≤ 32 * (C.input.card + W) := by
  by_cases small : C.input.card + W ≤ 2^(4*d)
  · have pos : 0 < 2^d := Nat.pow_pos (by decide)
    have lower : d * (Fintype.card X * L) ≤
        16 * ∑ r ∈ Ico (2^d) L, C.weight (4*L-r) := by
      have h := bands (fun r => C.weight (4*L-r)) (Fintype.card X * L) d d
      rw [← dim] at h
      exact h (fun _ hr => C.calibrated budget dim size small hr)
    have upper := C.reverseCharge budget (4*L) (2^d) L pos (by omega)
    rw [← size] at upper
    have np : 0 < Fintype.card X := size.symm ▸ Nat.pow_pos (by decide)
    apply Nat.le_of_mul_le_mul_left _ np
    calc
      Fintype.card X * (d*L) = d * (Fintype.card X * L) := by ring
      _ ≤ _ := lower.trans (Nat.mul_le_mul_left 16 upper) |>.trans (by
        rw [show Fintype.card X * (32 * (C.input.card + W)) =
          32 * (Fintype.card X * C.input.card) + 32 * (Fintype.card X * W) by ring]
        omega)
  · have hd : d ≤ L := by rw [dim]; have := twice (d+d); omega
    have e : L * L = 2^(4*d) := by rw [dim, ← pow_add, show d+d+(d+d) = 4*d by omega]
    have cap := Nat.mul_le_mul_right L hd
    omega

#print axioms oneStep
end Step

/-- Summing (1) along decreasing evaluations. P consists of physical pins. -/
theorem chain [DecidableEq P] (s : Finset ℕ) (m : ℕ → ℕ) (fallen : ℕ → Finset P)
    {d L : ℕ} (once : ∀ i j, i < j → ∀ e ∈ fallen i, e ∉ fallen j)
    (large : ∀ i ∈ s, d*L ≤ 32 * (m i + (fallen i).card)) :
    s.card * (d*L) ≤ 32 * ((∑ i ∈ s, m i) + Fintype.card P) := by
  have dis : (↑s : Set ℕ).PairwiseDisjoint fallen := by
    intro i _ j _ h
    apply disjoint_left.mpr
    intro e ei ej
    rcases Nat.lt_or_gt_of_ne h with lt | gt
    · exact once i j lt e ei ej
    · exact once j i gt e ej ei
  have pins : ∑ i ∈ s, (fallen i).card ≤ Fintype.card P := by
    rw [← card_biUnion dis]
    exact card_le_univ _
  calc
    _ = ∑ _i ∈ s, d*L := by simp
    _ ≤ ∑ i ∈ s, 32 * (m i + (fallen i).card) := sum_le_sum large
    _ ≤ _ := by
      rw [← mul_sum, sum_add_distrib]
      exact Nat.mul_le_mul_left _ (Nat.add_le_add_left pins _)

#print axioms chain
end TraceLoss
