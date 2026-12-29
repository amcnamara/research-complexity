import Avoid
import Overlap
import Routing
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Individual cut thresholds and a weighted rank bound for arbitrary
   sums of products on several partitions. -/
namespace Prices
open Finset Matrix

def target (q h : ℕ) := (h+q-1)/(2*q-1)

lemma affordable (q h : ℕ) (hq : 0 < q) :
    target q h + (q-1)*(2*target q h-1) ≤ h := by
  have le := Nat.div_mul_le_self (h+q-1) (2*q-1)
  change target q h * (2*q-1) ≤ h+q-1 at le
  cases hd : target q h with
  | zero => simp
  | succ a =>
    rw [hd] at le
    cases q with
    | zero => omega
    | succ n =>
      rw [show 2*n.succ-1 = 2*n+1 by omega, show h+n.succ-1 = h+n by omega] at le
      rw [show 2*a.succ-1 = 2*a+1 by omega, Nat.succ_sub_one]
      nlinarith

section Choices
open CutAvoid
variable {J G : Type} [Fintype J] [Fintype G] {P : G → Type}

/-- Choose the two positions in each group, with a different certified
    number of split groups on each cut. No joint tail estimate is needed. -/
theorem individual (side : J → ∀ g, P g → Bool)
    (ref : ∀ g, P g) (h : J → ℕ)
    (cross : ∀ k, ∃ B : Finset G, h k ≤ B.card ∧
      ∀ g ∈ B, ∃ u v, side k g u = true ∧ side k g v = false) :
    ∃ row col, ∀ k, (target (Fintype.card J) (h k) : ℤ) ≤
      |imbalance side k row col| := by
  classical
  let Slots (p : G × Bool) := P p.1
  let d (j : J) := target (Fintype.card J) (h j)
  have step (k) (i : G × Bool) (u w : Slots i) :
      value side k i u - value side k i w ≤ 1 := by
    unfold value
    split_ifs <;> decide
  have peak (k) : ∃ y : ∀ p, Slots p,
      (h k : ℤ) ≤ total (A := Slots) (value side k) y := by
    obtain ⟨B, size, split⟩ := cross k
    have pick (g : G) : ∃ u v, ((if side k g u then (1 : ℤ) else 0) -
        (if side k g v then (1 : ℤ) else 0)) = if g ∈ B then 1 else 0 := by
      by_cases hg : g ∈ B
      · obtain ⟨u,v,hu,hv⟩ := split g hg
        exact ⟨u, v, by simp [hu,hv,hg]⟩
      · exact ⟨ref g, ref g, by simp [hg]⟩
    choose row col ok using pick
    let y : ∀ p, Slots p := fun p => if p.2 then row p.1 else col p.1
    refine ⟨y, ?_⟩
    rw [readPair]
    change (h k : ℤ) ≤ imbalance side k row col
    unfold imbalance
    simp_rw [ok]
    simpa [sum_boole] using (show (h k : ℤ) ≤ B.card by exact_mod_cast size)
  have feasible : ∃ z : ∀ p, Slots p, meets (A := Slots) (value side) d univ z := by
    apply simultaneous (A := Slots) (value side) d univ (fun p => ref p.1) step
    intro r _ hr
    obtain ⟨k, hk, best⟩ := exists_max_image r d hr
    obtain ⟨y, hy⟩ := peak k
    refine ⟨k, hk, y, le_trans ?_ hy⟩
    have price : (∑ j ∈ r.erase k, (2*d j-1)) ≤
        (Fintype.card J-1)*(2*d k-1) := by
      calc
        _ ≤ ∑ _j ∈ r.erase k, (2*d k-1) := by
          apply sum_le_sum
          intro j hj
          have m := best j (mem_of_mem_erase hj)
          omega
        _ ≤ _ := by
          rw [sum_const, nsmul_eq_mul, Nat.cast_id, card_erase_of_mem hk]
          exact Nat.mul_le_mul_right _ (Nat.sub_le_sub_right (card_le_univ _) _)
    have pos : 0 < Fintype.card J := Fintype.card_pos_iff.mpr ⟨k⟩
    have bound : d k + (∑ j ∈ r.erase k, (2*d j-1)) ≤ h k :=
      (Nat.add_le_add_left price _).trans (affordable _ _ pos)
    exact_mod_cast bound
  obtain ⟨z, hz⟩ := feasible
  refine ⟨fun g => z (g,true), fun g => z (g,false), fun k => ?_⟩
  rw [← readPair]
  exact hz k (mem_univ _)

#print axioms affordable
#print axioms individual
end Choices

section Price
variable {J : Type} [Fintype J]

noncomputable def price (r d : J → ℕ) : ℝ :=
  min 1 (∑ j, (r j : ℝ) / 2^d j)

/-- Inner dimensions of all the term factorizations bound the one rank.
    Inputs b and c count column bits on the row-rich side and row bits on
    the other side, respectively. -/
theorem discounted (p : ℕ) (r b c d : J → ℕ)
    (bias : ∀ j, b j + c j + d j ≤ p)
    (col : ∀ j, Fin (2 ^ p) → Fin (2 ^ b j))
    (row : ∀ j, Fin (2 ^ p) → Fin (2 ^ c j))
    (f : ∀ j, Fin (r j) → Fin (2 ^ p) → Fin (2 ^ b j) → ℝ)
    (g : ∀ j, Fin (r j) → Fin (2 ^ c j) → Fin (2 ^ p) → ℝ)
    (M : Matrix (Fin (2 ^ p)) (Fin (2 ^ p)) ℝ)
    (eq : ∀ x y, M x y = ∑ j, ∑ a, f j a x (col j y) * g j a (row j x) y) :
    (M.rank : ℝ) ≤ 2^p * price r d := by
  have rank := Routing.productSum r b c col row f g M eq
  have size := rank_le_card_width M
  rw [Fintype.card_fin] at size
  have pos : (0 : ℝ) < 2^p := by positivity
  rw [← div_le_iff₀' pos]
  refine le_min ((div_le_one pos).mpr (by exact_mod_cast size)) ?_
  rw [div_le_iff₀' pos, mul_sum]
  have bound : (M.rank : ℝ) ≤ ∑ j, (r j : ℝ) * 2 ^ (b j + c j) := by
    exact_mod_cast rank
  refine bound.trans (sum_le_sum fun j _ => ?_)
  rw [← mul_div_assoc, le_div_iff₀ (by positivity)]
  rw [mul_assoc, ← pow_add, mul_comm (2^p : ℝ)]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) (bias j)) (by positivity)

#print axioms discounted
variable {Y : Type} [Fintype Y]

/-- Sum overlap without renormalizing the projected matrices. The extra
    term represents the whole exceptional bin outside enabled patterns. -/
theorem summed (p : Y → ℕ) (r : J → ℕ) (d : Y → J → ℕ)
    (M : ∀ y, Matrix (Fin (2 ^ p y)) (Fin (2 ^ p y)) ℝ)
    (t : ∀ y, Fin (2 ^ p y) → ℝ) (u : Y → ℝ)
    (T e η δ : ℝ) (hn : 0 ≤ e) (he : 0 ≤ η) (ex : T^2 ≤ e*η)
    (norm : e + (∑ y, ∑ i, Overlap.colMass (M y) i) = 1)
    (hu : ∀ y, 0 ≤ u y)
    (ht : ∀ y i, 0 ≤ t y i) (cap : ∀ y i, t y i ≤ u y)
    (diag : ∀ y i, t y i ≤ |M y i i|)
    (bound : ∀ y, ((M y).rank : ℝ) ≤ 2^p y * price r (d y))
    (range : δ ≤ 1) (credit : 1-δ ≤ T + ∑ y, ∑ i, t y i) :
    (1-δ)^2 ≤ η + ∑ y, u y * 2^p y * price r (d y) := by
  let mass : Option Y → ℝ := fun a => Option.elim a e (fun y => ∑ i, Overlap.colMass (M y) i)
  let cost : Option Y → ℝ := fun a => Option.elim a η (fun y => u y * (M y).rank)
  let gain : Option Y → ℝ := fun a => Option.elim a T (fun y => ∑ i, t y i)
  have hm (a) : 0 ≤ mass a := by
    cases a with
    | none => exact hn
    | some y => exact sum_nonneg fun i _ => Overlap.massNonneg (M y) i
  have hc (a) : 0 ≤ cost a := by
    cases a with
    | none => exact he
    | some y => exact mul_nonneg (hu y) (Nat.cast_nonneg _)
  have hg (a) : gain a ^ 2 ≤ mass a * cost a := by
    cases a with
    | none => exact ex
    | some y => exact Overlap.overlap (M y) (u y) (hu y) (t y) (ht y) (cap y) (diag y)
  have comb := Overlap.combine gain mass cost hm hc hg
  simp only [Fintype.sum_option, gain, mass, cost, Option.elim, norm, one_mul] at comb
  refine (pow_le_pow_left₀ (sub_nonneg.mpr range) credit 2).trans (comb.trans ?_)
  refine add_le_add le_rfl (sum_le_sum fun y _ => ?_)
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (bound y) (hu y)

/-- Each cut can use its own weighted moment. -/
theorem average (r : J → ℕ) (d : Y → J → ℕ) (w : Y → ℝ) (hw : ∀ y, 0 ≤ w y)
    (cost : J → ℝ) (control : ∀ j, (∑ y, w y / 2^d y j) ≤ cost j) :
    (∑ y, w y * price r (d y)) ≤ ∑ j, (r j : ℝ) * cost j := by
  calc
    _ ≤ ∑ y, w y * ∑ j, (r j : ℝ) / 2^d y j :=
      sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (min_le_right _ _) (hw y)
    _ = ∑ j, (r j : ℝ) * ∑ y, w y / 2^d y j := by
      simp_rw [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro y _
      rw [← mul_div_assoc, ← mul_div_assoc, mul_comm]
    _ ≤ _ := sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_left (control j) (by positivity)

#print axioms summed
#print axioms average
end Price

section Selectors
variable {E : Type} [Fintype E]

lemma rounded (q h : ℕ) (hq : 0 < q) :
    h ≤ (q-1) + (2*q-1)*target q h := by
  have small := Nat.mod_lt (h+q-1) (show 0 < 2*q-1 by omega)
  have eq := Nat.mod_add_div (h+q-1) (2*q-1)
  unfold target
  omega

def hits (x : E → Bool) := ∑ i, (x i).toNat

/-- Sum over the fair selectors along one crossing matching. -/
theorem moment (E : Type) [Fintype E] [DecidableEq E] (q : ℕ) (hq : 0 < q)
    (z : ℝ) (hp : 0 ≤ z) (hl : z ≤ 1) (hz : z^(2*q-1) = 1/2) :
    z^(q-1) * (∑ x : E → Bool, (1/2 : ℝ)^target q (hits x))
      ≤ (1+z)^Fintype.card E := by
  classical
  let g (_ : E) (b : Bool) := z ^ b.toNat
  rw [mul_sum]
  calc
    _ ≤ ∑ x : E → Bool, z ^ hits x := by
      apply sum_le_sum
      intro x _
      rw [← hz, ← pow_mul, ← pow_add]
      exact pow_le_pow_of_le_one hp hl (rounded q (hits x) hq)
    _ = ∑ x : E → Bool, ∏ i, g i (x i) := by simp [g, hits, prod_pow_eq_pow_sum]
    _ = ∏ i, ∑ b, g i b := (Fintype.prod_sum g).symm
    _ = _ := by simp [g, Fintype.sum_bool, add_comm]

#print axioms rounded
#print axioms moment
end Selectors
end Prices
