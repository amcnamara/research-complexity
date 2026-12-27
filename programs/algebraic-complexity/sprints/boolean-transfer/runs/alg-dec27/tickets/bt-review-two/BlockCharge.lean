import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.Image
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring

/- Independent counting lemma for the designated factor. All sums are finite
   integer counts. The terminal cost may be scaled by a common denominator.
   The cost bound for each image is an explicit hypothesis. -/
namespace BlockCharge

variable {A B : Type*} [DecidableEq A] [DecidableEq B]

/-- A prefix hits each image label once for free. -/
def weight (f : A → B) (s : Finset A) : ℕ := 2 ^ (s.card - (s.image f).card)

/-- Sum terminal costs over all ordered extensions without replacement. -/
def total (pool : Finset A) (cost : Finset A → ℕ) (s : Finset A) : ℕ → ℕ
  | 0 => cost s
  | t + 1 => ∑ x ∈ pool \ s, total pool cost (insert x s) t

def count (N i : ℕ) : ℕ → ℕ
  | 0 => 1
  | t + 1 => (N - i) * count N (i + 1) t

theorem step (pool s : Finset A) (f : A → B) (q : ℕ)
    (sub : s ⊆ pool) (width : ∀ b, (pool.filter fun x => f x = b).card ≤ q + 1) :
    ∑ x ∈ pool \ s, weight f (insert x s) ≤
      (pool.card - s.card + s.card * q) * weight f s := by
  have small (b) (hb : b ∈ s.image f) :
      ((pool \ s).filter fun x => f x = b).card ≤ q := by
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hb
    have inc : ((pool \ s).filter fun x => f x = f a) ⊆
        (pool.filter fun x => f x = f a).erase a := by
      intro x hx
      obtain ⟨hx, eq⟩ := Finset.mem_filter.mp hx
      obtain ⟨hp, hn⟩ := Finset.mem_sdiff.mp hx
      exact Finset.mem_erase.mpr ⟨fun e => hn (e.symm ▸ ha), Finset.mem_filter.mpr ⟨hp, eq⟩⟩
    apply (Finset.card_le_card inc).trans
    have mem : a ∈ pool.filter (fun x => f x = f a) := Finset.mem_filter.mpr ⟨sub ha, rfl⟩
    rw [Finset.card_erase_of_mem mem]
    exact Nat.sub_le_iff_le_add.mpr (width _)
  have cover : ((pool \ s).filter fun x => f x ∈ s.image f) ⊆
      (s.image f).biUnion (fun b => (pool \ s).filter fun x => f x = b) := by
    intro x hx
    obtain ⟨hx, hx'⟩ := Finset.mem_filter.mp hx
    exact Finset.mem_biUnion.mpr ⟨f x, hx', Finset.mem_filter.mpr ⟨hx, rfl⟩⟩
  have card := (Finset.card_le_card cover).trans
    ((Finset.card_biUnion_le_card_mul _ _ q small).trans
      (Nat.mul_le_mul_right q Finset.card_image_le))
  calc
    _ = ∑ x ∈ pool \ s, (1 + if f x ∈ s.image f then 1 else 0) * weight f s := by
      apply Finset.sum_congr rfl
      intro x hx
      unfold weight
      rw [Finset.card_insert_of_not_mem (Finset.mem_sdiff.mp hx).2, Finset.image_insert]
      by_cases h : f x ∈ s.image f
      · rw [if_pos h, Finset.insert_eq_of_mem h]
        have le : (s.image f).card ≤ s.card := Finset.card_image_le
        rw [show s.card + 1 - (s.image f).card = s.card - (s.image f).card + 1 by omega,
          pow_succ, Nat.mul_comm]
      · rw [if_neg h, Finset.card_insert_of_not_mem h, Nat.add_sub_add_right]
        simp
    _ ≤ _ := by
      rw [← Finset.sum_mul, Finset.sum_add_distrib, Finset.sum_const, ← Finset.card_filter,
        nsmul_eq_mul, Nat.cast_id, mul_one, Finset.card_sdiff sub]
      exact Nat.mul_le_mul_right _ (Nat.add_le_add_left card _)

/-- Integer bound on the price of one additional allowed slot per block. -/
theorem double (a m : ℕ) (pos : 0 < m) (room : 2 * m ≤ a) :
    (a + 1)^m ≤ 2 * a^m := by
  have aux (k : ℕ) (hk : k ≤ m) : (a - k) * (a + 1)^k ≤ a * a^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      have z : (a - (k + 1)) * (a + 1) ≤ (a - k) * a := by
        conv => rhs; rw [show a - k = a - (k + 1) + 1 by omega]
        rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
        omega
      calc
        _ = (a - (k + 1)) * (a + 1) * (a + 1)^k := by rw [pow_succ]; ring
        _ ≤ (a - k) * a * (a + 1)^k := Nat.mul_le_mul_right _ z
        _ = ((a - k) * (a + 1)^k) * a := by ring
        _ ≤ (a * a^k) * a := Nat.mul_le_mul_right _ (ih (by omega))
        _ = _ := by rw [pow_succ]; ring
  apply Nat.le_of_mul_le_mul_left _ (show 0 < a - m by omega)
  calc
    _ ≤ a * a^m := aux m (by omega)
    _ ≤ (a - m) * 2 * a^m := Nat.mul_le_mul_right _ (by omega)
    _ = _ := by ring

theorem growth (m q : ℕ) (pos : 0 < m) :
    (2 * m + q)^m ≤ 2^q * (2 * m)^m := by
  induction q with
  | zero => simp
  | succ q ih =>
    calc
      _ ≤ 2 * (2 * m + q)^m := double _ m pos (by omega)
      _ ≤ 2 * (2^q * (2 * m)^m) := Nat.mul_le_mul_left _ ih
      _ = _ := by rw [pow_succ]; ring

/-- Uniform extension bound with no independence between different partitions.
The numerator of the repeat-hit probability is at most i*q after i draws. -/
theorem prefixes (pool s : Finset A) (f : A → B) (cost : Finset A → ℕ)
    (m q d L t : ℕ)
    (size : 2 * m * m ≤ pool.card)
    (width : ∀ b, (pool.filter fun x => f x = b).card ≤ q + 1)
    (terminal : ∀ u ⊆ pool, u.card = m → d * cost u ≤ L * weight f u)
    (sub : s ⊆ pool) (len : s.card + t = m) :
    (d * total pool cost s t) * (2*m)^t ≤
      L * weight f s * count pool.card s.card t * (2*m+q)^t := by
  induction t generalizing s with
  | zero =>
    have terminal' := terminal s sub (by omega)
    simpa only [total, count, pow_zero, mul_one] using terminal'
  | succ t ih =>
    have enough : 2 * m * s.card ≤ pool.card - s.card := by
      have p := Nat.mul_le_mul_left (2*m) (show s.card + 1 ≤ m by omega)
      rw [Nat.mul_add, Nat.mul_one] at p
      omega
    have price : (pool.card - s.card + s.card * q) * (2*m) ≤
        (pool.card - s.card) * (2*m + q) := by
      calc
        _ = (pool.card - s.card) * (2*m) + 2 * m * s.card * q := by ring
        _ ≤ (pool.card - s.card) * (2*m) + (pool.card - s.card) * q :=
          Nat.add_le_add_left (Nat.mul_le_mul_right q enough) _
        _ = _ := by ring
    let Z := count pool.card (s.card + 1) t * (2*m+q)^t
    have inner : (d * total pool cost s (t + 1)) * (2*m)^t ≤
        (∑ x ∈ pool \ s, weight f (insert x s)) * (L * Z) := by
      rw [total, Finset.mul_sum, Finset.sum_mul, Finset.sum_mul]
      apply Finset.sum_le_sum
      intro x hx
      obtain ⟨mem, fresh⟩ := Finset.mem_sdiff.mp hx
      have card := Finset.card_insert_of_not_mem fresh
      have bound := ih (insert x s) (Finset.insert_subset mem sub) (by omega)
      rw [card] at bound
      exact bound.trans_eq (by unfold Z; ring)
    rw [pow_succ (2*m), ← Nat.mul_assoc]
    calc
      _ ≤ ((∑ x ∈ pool \ s, weight f (insert x s)) * (L * Z)) * (2*m) :=
        Nat.mul_le_mul_right _ inner
      _ ≤ ((pool.card - s.card + s.card * q) * weight f s * (L * Z)) * (2*m) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (step pool s f q sub width))
      _ = (pool.card - s.card + s.card * q) * (2*m) * (L * weight f s * Z) := by ring
      _ ≤ (pool.card - s.card) * (2*m + q) * (L * weight f s * Z) :=
        Nat.mul_le_mul_right _ price
      _ = _ := by unfold Z; rw [count, pow_succ]; ring

/-- After scaling the terminal inequality by 2^q, the expected cost is at
most L. In the application r = q + 1 is the size of the largest data block. -/
theorem designated (pool : Finset A) (f : A → B) (cost : Finset A → ℕ)
    (m q L : ℕ) (pos : 0 < m) (size : 2 * m * m ≤ pool.card)
    (width : ∀ b, (pool.filter fun x => f x = b).card ≤ q + 1)
    (terminal : ∀ u ⊆ pool, u.card = m → 2^q * cost u ≤ L * weight f u) :
    total pool cost ∅ m ≤ L * count pool.card 0 m := by
  have h := prefixes pool ∅ f cost m q (2^q) L m size width terminal
    (Finset.empty_subset _) (by simp)
  have e : weight f ∅ = 1 := by simp [weight]
  rw [e, Nat.mul_one, Finset.card_empty] at h
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^q * (2*m)^m from
    Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by omega)))
  calc
    _ = (2^q * total pool cost ∅ m) * (2*m)^m := by ring
    _ ≤ _ := h
    _ ≤ _ := Nat.mul_le_mul_left _ (growth m q pos)

#print axioms step
#print axioms designated

omit [DecidableEq A] in
/-- Count the unused-bit strings for a designated monomial. The factor
2^other pays for slicing all other blocks. -/
theorem image_bound (f : A → B) (u : Finset A)
    (q k other unused leaves cost : ℕ)
    (fits : q + 1 ≤ unused + k)
    (budget : k + other ≤ u.card - (u.image f).card + 1)
    (cap : cost ≤ leaves * 2^(unused - (q + 1 - k)) * 2^other)
    (selected : k ≤ q + 1) :
    2^q * cost ≤ (leaves * 2^unused) * weight f u := by
  have exp : q + (unused - (q + 1 - k)) + other ≤ unused + (u.card - (u.image f).card) := by
    omega
  calc
    _ ≤ 2^q * (leaves * 2^(unused - (q + 1 - k)) * 2^other) := Nat.mul_le_mul_left _ cap
    _ = leaves * 2^(q + (unused - (q + 1 - k)) + other) := by rw [pow_add, pow_add]; ring
    _ ≤ leaves * 2^(unused + (u.card - (u.image f).card)) :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) exp)
    _ = _ := by unfold weight; rw [pow_add]; ring

#print axioms image_bound

end BlockCharge
