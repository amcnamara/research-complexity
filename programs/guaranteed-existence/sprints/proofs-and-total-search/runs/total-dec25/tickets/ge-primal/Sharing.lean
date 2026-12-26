import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- Signed ORD. The comparison matrix has ones on its diagonal so that a
   product over a block already excludes the vertex's self-comparison.
   Complementarity suffices; integrality of entries could be relaxed. -/
namespace Sharing
open Finset

variable {V : Type*} [DecidableEq V]

structure Comparison (V : Type*) where
  edge : V → V → ℤ
  diag : ∀ i, edge i i = 1
  flip : ∀ {i j}, i ≠ j → edge j i = 1 - edge i j

variable (t : Comparison V) {B R S : Finset V} {i r : V}

def wins (S : Finset V) (i : V) := ∏ j ∈ S, t.edge i j

def miss (S : Finset V) := 1 - ∑ i ∈ S, wins t S i

def mixed (S : Finset V) (i r : V) :=
  ∑ k ∈ S, wins t S k *
    (t.edge k i * t.edge i r * t.edge r k + t.edge k r * t.edge r i * t.edge i k)

lemma withVertex (hi : i ∉ S) (k : V) :
    wins t (insert i S) k = t.edge k i * wins t S k :=
  prod_insert hi

lemma oneMore (hi : i ∉ S) :
    miss t (insert i S) =
      1 - wins t S i - ∑ k ∈ S, t.edge k i * wins t S k := by
  unfold miss
  rw [sum_insert hi]
  simp only [withVertex t hi, t.diag, one_mul, sub_add_eq_sub_sub]

lemma change (hi : i ∉ S) :
    miss t (insert i S) - miss t S =
      (∑ k ∈ S, wins t S k * t.edge i k) - wins t S i := by
  rw [oneMore t hi]
  unfold miss
  have e : (∑ k ∈ S, t.edge k i * wins t S k) =
      (∑ k ∈ S, wins t S k) - ∑ k ∈ S, wins t S k * t.edge i k := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro k hk
    rw [t.flip (show i ≠ k from fun h => hi (h.symm ▸ hk))]
    ring
  rw [e]
  ring

/-- Equation (2), with the shared term unguarded. -/
theorem split (h : Disjoint B R) :
    miss t (B ∪ R) = miss t R +
      (∑ i ∈ B, wins t B i * (miss t (insert i R) - miss t R)) +
      ∑ j ∈ R, wins t R j * miss t (insert j B) := by
  have l : (∑ i ∈ B, wins t B i * (miss t (insert i R) - miss t R)) =
      (∑ i ∈ B, ∑ j ∈ R, wins t B i * (wins t R j * t.edge i j)) -
        ∑ i ∈ B, wins t (B ∪ R) i := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro i hi
    rw [change t (disjoint_left.mp h hi), mul_sub, mul_sum]
    simp only [wins, prod_union h]
  have rr : (∑ j ∈ R, wins t R j * miss t (insert j B)) =
      (∑ j ∈ R, wins t R j) - (∑ j ∈ R, wins t (B ∪ R) j) -
      ∑ j ∈ R, ∑ i ∈ B, wins t B i * (wins t R j * t.edge i j) := by
    rw [← sum_sub_distrib, ← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro j hj
    rw [oneMore t (disjoint_left.mp h.symm hj), mul_sub, mul_sub, mul_one, mul_sum]
    have e : wins t (B ∪ R) j = wins t R j * wins t B j := by
      simp only [wins, prod_union h, mul_comm]
    rw [e]
    congr 1
    refine sum_congr rfl ?_
    intro i _
    ring
  rw [l, rr, sum_comm (s := B) (t := R)]
  unfold miss
  rw [sum_union h]
  ring

/-- Equation (3), including both orientations, with no promise on S. -/
theorem insertion (hi : i ∉ S) (hr : r ∉ S) (hne : i ≠ r) :
    miss t (insert i (insert r S)) - miss t (insert r S) =
      t.edge i r * (miss t (insert i S) - miss t (insert r S)) + mixed t S i r := by
  have e : (∑ k ∈ S, wins t (insert r S) k * t.edge i k) =
      t.edge i r * ((∑ k ∈ S, wins t S k * t.edge i k) -
        ∑ k ∈ S, wins t S k * t.edge r k) + mixed t S i r := by
    unfold mixed
    rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl ?_
    intro k hk
    rw [withVertex t hr, t.flip hne, t.flip (show i ≠ k from fun h => hi (h.symm ▸ hk)),
        t.flip (show r ≠ k from fun h => hr (h.symm ▸ hk))]
    ring
  rw [change t (show i ∉ insert r S by simp [hi, hne]), sum_insert hr, e,
      withVertex t hr, withVertex t hr, t.diag]
  have aux (a b c : ℤ) : a - b = (a - c) - (b - c) := by ring
  rw [aux (miss t (insert i S)) (miss t (insert r S)) (miss t S),
    change t hi, change t hr]
  ring

#print axioms split
#print axioms insertion
end Sharing

namespace Sharing
open Finset
variable {V : Type*} [DecidableEq V] {U S R : Finset V} {i r : V}

/-- Syntax with denotation. The indices are the number of signed unit
    occurrences, degree ceiling, and value as a function of the comparisons.
    Only a global star or a directed triangle can start a nonempty proof.
    Products by a local star count all literals other than the diagonal. -/
inductive Expansion (U : Finset V) : ℕ → ℕ → (Comparison V → ℤ) → Prop where
  | zero (d) : Expansion U 0 d (fun _ => 0)
  | star {i} (hi : i ∈ U) : Expansion U 1 (U.card - 1) (fun t => wins t U i)
  | cycle {i j k : V} (hi : i ∈ U) (hj : j ∈ U) (hk : k ∈ U)
      (a : i ≠ j) (b : j ≠ k) (c : k ≠ i) :
      Expansion U 1 3 (fun t => t.edge i j * t.edge j k * t.edge k i)
  | edge {m d f i j} (hi : i ∈ U) (hj : j ∈ U) (hne : i ≠ j)
      (p : Expansion U m d f) :
      Expansion U m (d+1) (fun t => t.edge i j * f t)
  | localStar {m d f S i} (hS : S ⊆ U) (hi : i ∈ S) (p : Expansion U m d f) :
      Expansion U m (d+(S.card-1)) (fun t => wins t S i * f t)
  | add {m l d f g} (p : Expansion U m d f) (q : Expansion U l d g) :
      Expansion U (m+l) d (fun t => f t + g t)
  | sub {m l d f g} (p : Expansion U m d f) (q : Expansion U l d g) :
      Expansion U (m+l) d (fun t => f t - g t)
  | sum {m d} (A : Finset V) (f : V → Comparison V → ℤ)
      (p : ∀ j ∈ A, Expansion U m d (f j)) :
      Expansion U (A.card*m) d (fun t => ∑ j ∈ A, f j t)
  | raise {m d e f} (h : d ≤ e) (p : Expansion U m d f) : Expansion U m e f

omit [DecidableEq V] in
theorem payMixed (hS : S ⊆ U) (hpos : 1 ≤ S.card) (hi : i ∈ U) (hr : r ∈ U)
    (his : i ∉ S) (hrs : r ∉ S) (hne : i ≠ r) :
    Expansion U (S.card*2) (S.card+2) (fun t => mixed t S i r) := by
  unfold mixed
  refine Expansion.sum S (fun k t => wins t S k *
    (t.edge k i * t.edge i r * t.edge r k + t.edge k r * t.edge r i * t.edge i k)) ?_
  intro k hk
  have hki : k ≠ i := fun h => his (h ▸ hk)
  have hkr : k ≠ r := fun h => hrs (h ▸ hk)
  rw [show S.card + 2 = 3 + (S.card - 1) by omega]
  exact .localStar hS hk (.add
    (.cycle (hS hk) hi hr hki hne hkr.symm)
    (.cycle (hS hk) hr hi hkr hne.symm hki.symm))

lemma pair (t : Comparison V) (hne : i ≠ r) : miss t {i,r} = 0 := by
  rw [oneMore t (show i ∉ ({r} : Finset V) by simp [hne])]
  simp [wins, t.diag, t.flip hne]

theorem payThree (hS : S ⊆ U) (h : S.card = 3) :
    Expansion U 2 3 (fun t => miss t S) := by
  obtain ⟨i,r,k,hir,hik,hrk,rfl⟩ := card_eq_three.mp h
  have hi : i ∉ ({k} : Finset V) := by simp [hik]
  have hr : r ∉ ({k} : Finset V) := by simp [hrk]
  have e : (fun t => miss t {i,r,k}) = (fun t => mixed t {k} i r) := by
    funext t
    simpa [pair t hrk, pair t hik] using insertion t hi hr hir
  rw [e]
  simpa using payMixed (S := {k}) (U := U) (by simpa using hS (show k ∈ ({i,r,k} : Finset V) by simp))
    (by simp) (hS (by simp)) (hS (by simp)) hi hr hir

/-- On four and five vertices this split gives the same charges as Appendix C. -/
def cost (n : ℕ) : ℕ :=
  if n < 3 then 0 else if n = 3 then 2 else
  let b := n / 2
  let a := n - b
  cost b + a * ((cost b + cost b) + (b - 1) * 2) + b * cost (a + 1)
termination_by n
decreasing_by all_goals omega

/-- Cost of (3) on a block R of at least two vertices. -/
theorem payChange (hR : R ⊆ U) (hb : 2 ≤ R.card) (hi : i ∈ U) (hir : i ∉ R)
    (ih : ∀ A : Finset V, A ⊆ U → A.card = R.card →
      Expansion U (cost R.card) R.card (fun t => miss t A)) :
    Expansion U (cost R.card + cost R.card + (R.card - 1)*2) (R.card+1)
      (fun t => miss t (insert i R) - miss t R) := by
  obtain ⟨r, hr⟩ := card_pos.mp (show 0 < R.card by omega)
  let S := R.erase r
  have e : insert r S = R := insert_erase hr
  have hsr : S ⊆ R := erase_subset _ _
  have sc : S.card = R.card - 1 := card_erase_of_mem hr
  have his : i ∉ S := fun h => hir (hsr h)
  have hrs : r ∉ S := R.not_mem_erase r
  have hne : i ≠ r := fun h => hir (h.symm ▸ hr)
  have eq : (fun t => miss t (insert i R) - miss t R) =
      (fun t => t.edge i r * (miss t (insert i S) - miss t R) + mixed t S i r) := by
    funext t
    simpa only [e] using insertion t his hrs hne
  rw [eq]
  have alt := ih (insert i S) (insert_subset hi (hsr.trans hR))
    (by rw [card_insert_of_not_mem his]; omega)
  have mid := payMixed (hsr.trans hR) (by omega) hi (hR hr) his hrs hne
  rw [show S.card + 2 = R.card + 1 by omega, sc] at mid
  exact .add (.edge hi (hR hr) hne (.sub alt (ih R hR rfl))) mid


theorem payMiss (n : ℕ) (hn : 0 < n) (hS : S ⊆ U) (hc : S.card = n) :
    Expansion U (cost n) n (fun t => miss t S) := by
  induction n using Nat.strong_induction_on generalizing S with
  | h n ih =>
    rw [cost]
    split_ifs with hlt hthree
    · have e : (fun t => miss t S) = (fun _ => 0) := by
        funext t
        rcases (show S.card = 1 ∨ S.card = 2 by omega) with h1|h2
        · obtain ⟨i, rfl⟩ := card_eq_one.mp h1
          simp [miss, wins, t.diag]
        · obtain ⟨i, r, hne, rfl⟩ := card_eq_two.mp h2
          exact pair t hne
      rw [e]
      exact .zero _
    · subst n
      rw [hthree]
      exact payThree hS hthree
    · obtain ⟨R, hrs, hrc⟩ := exists_subset_card_eq (show n / 2 ≤ S.card by omega)
      let B := S \ R
      have hb : B.card = n - n / 2 := by rw [show B = S \ R from rfl, card_sdiff hrs, hc, hrc]
      have hbu : B ⊆ U := (sdiff_subset : S \ R ⊆ S).trans hS
      have hru : R ⊆ U := hrs.trans hS
      have hd : Disjoint B R := sdiff_disjoint
      have e : (fun t => miss t S) = (fun t => miss t R +
          (∑ i ∈ B, wins t B i * (miss t (insert i R) - miss t R)) +
          ∑ j ∈ R, wins t R j * miss t (insert j B)) := by
        funext t
        simpa only [show B ∪ R = S from sdiff_union_of_subset hrs] using split t hd
      have child : ∀ A : Finset V, A ⊆ U → A.card = R.card →
          Expansion U (cost R.card) R.card (fun t => miss t A) :=
        fun _ hA ha => ih _ (by omega) (by omega) hA ha
      have left := Expansion.sum B
        (fun i t => wins t B i * (miss t (insert i R) - miss t R))
        (fun i hi => Expansion.localStar hbu hi (payChange hru (by omega)
          (hbu hi) (disjoint_left.mp hd hi) child))
      have right := Expansion.sum R
        (fun j t => wins t R j * miss t (insert j B))
        (fun j hj => Expansion.localStar hru hj (ih (B.card+1) (by omega) (by omega)
          (insert_subset (hru hj) hbu) (card_insert_of_not_mem (disjoint_left.mp hd.symm hj))))
      rw [show R.card + 1 + (B.card - 1) = n by omega] at left
      rw [show B.card + 1 + (R.card - 1) = n by omega] at right
      have p := Expansion.add (.add (.raise (show R.card ≤ n by omega)
        (child R hru rfl)) left) right
      rw [hb, hrc] at p
      rw [e]
      exact p

/-- Uniform in all comparisons on this vertex type. Only the full stars
    of U are axioms. The triangle part uses the cost recurrence above. -/
theorem ordering (U : Finset V) (hu : 0 < U.card) :
    Expansion U (cost U.card + U.card) U.card (fun _ => 1) := by
  have p := payMiss _ hu (Subset.refl U) rfl
  have q := Expansion.sum U (fun i t => wins t U i)
    (fun _ hi => Expansion.raise (Nat.sub_le _ 1) (Expansion.star hi))
  simpa only [miss, sub_add_cancel, Nat.mul_one] using Expansion.add p q

#print axioms ordering
end Sharing
