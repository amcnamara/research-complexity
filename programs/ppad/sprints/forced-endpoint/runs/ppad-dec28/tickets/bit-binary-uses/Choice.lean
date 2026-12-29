import Adaptive
import Mathlib.Tactic.Linarith

/-!
The row-selection argument for simultaneous successor and predecessor taps.
Only the row and data mask of HiddenRows.Q are needed here. Other masks
can be arbitrary. Indices are zero based.
-/
namespace TwoUses
open HiddenRows Finset

structure Scale (k n b t : Nat) : Prop where
  rows : n = 8*b
  spare : 3*(k*k)+3 ≤ t
  room : t ≤ b
  sparse : n*(t*2^k) ≤ b*b
  pos : 0 < b

theorem parameters {k : Nat} (hk : 1 ≤ k) :
    Scale k (256*(2^k)^4) (32*(2^k)^4) (8*(2^k)^2) := by
  have grow : k+1 ≤ 2^k := by
    clear hk
    induction k with
    | zero => decide
    | succ k ih =>
      rw [pow_succ]
      omega
  have lo : 2 ≤ 2^k := by omega
  have one : 1 ≤ (2^k)^2 := Nat.one_le_pow _ _ (by omega)
  constructor
  · ring
  · nlinarith [Nat.mul_le_mul grow grow]
  · nlinarith [Nat.mul_le_mul_left ((2^k)^2) one]
  · have h := Nat.mul_le_mul_left ((2^k)^7) lo
    nlinarith
  · exact Nat.mul_pos (by decide) (Nat.pow_pos (by omega))

def exceptions (k n t : Nat) (l : Log) (p : Nat) :=
  (light k n l).filter fun i => (cls n l i p).card ≤ t

def Good (k n b t : Nat) (l : Log) (p : Nat) :=
  (exceptions k n t l p).card ≤ b

theorem smallClasses {k n i : Nat} {l : Log} (h : cost i l ≤ k)
    (t : Nat) (U : Finset Nat) (sub : U ⊆ range n) :
    (U.filter fun p => (cls n l i p).card ≤ t).card ≤ t*2^k := by
  let A := U.filter fun p => (cls n l i p).card ≤ t
  let f := fun p => code Q.data i p l
  have toRange : ∀ p ∈ A, f p ∈ range (2^k) :=
    fun p _ => mem_range.mpr ((small Q.data i p l).trans_le
      (Nat.pow_le_pow_right (by decide) h))
  rw [← card_range (2^k)]
  refine card_le_mul_card_image_of_maps_to toRange t ?_
  intro z _
  let G := A.filter fun p => f p = z
  change G.card ≤ t
  by_cases he : G = ∅
  · simp [he]
  obtain ⟨p,hp⟩ := nonempty_iff_ne_empty.mpr he
  obtain ⟨hp',ep⟩ := mem_filter.mp hp
  refine (card_le_card (t := cls n l i p) ?_).trans (mem_filter.mp hp').2
  intro a ha
  obtain ⟨h',e⟩ := mem_filter.mp ha
  exact mem_filter.mpr ⟨sub (mem_filter.mp h').1, ep.trans e.symm⟩

theorem pickGood {k n b t : Nat} (s : Scale k n b t) (l : Log)
    (U : Finset Nat) (sub : U ⊆ range n) (big : b < U.card) :
    ∃ p ∈ U, Good k n b t l p := by
  by_contra no
  have lower : b*b < ∑ p ∈ U, (exceptions k n t l p).card := by
    have h := sum_le_sum (s := U) (f := fun _ => b)
      (g := fun p => (exceptions k n t l p).card)
      (fun p hp => Nat.le_of_lt (Nat.lt_of_not_ge (fun le => no ⟨p,hp,le⟩)))
    rw [sum_const] at h
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right big s.pos) h
  have upper := sum_le_sum (s := light k n l)
    (f := fun i => (U.filter fun p => (cls n l i p).card ≤ t).card)
    (g := fun _ => t*2^k)
    (fun i hi => smallClasses (l := l) (i := i) (mem_filter.mp hi).2 t U sub)
  rw [sum_const] at upper
  have card : (light k n l).card ≤ n := (card_filter_le _ _).trans (by simp)
  have total := upper.trans ((Nat.mul_le_mul_right _ card).trans s.sparse)
  simp only [exceptions,card_filter] at lower total
  rw [sum_comm] at lower
  exact Nat.not_le_of_lt lower total

/-- The row is light even after the new block and both old columns have
    many possible spares. Its own output index is usable in the next block. -/
theorem pickRow {k n b t : Nat} (s : Scale k n b t)
    (l qs : Log) (budget : l.length ≤ k*b) (len : qs.length ≤ b)
    (p q : Nat) (hp : Good k n b t l p) (hq : Good k n b t l q)
    (u : Finset Nat) (room : u.card ≤ t) :
    ∃ i, i < n ∧ i ∉ u ∧ cost i (qs ++ l) ≤ k ∧ Good k n b t (qs ++ l) i ∧
      t < (cls n (qs ++ l) i p).card ∧ t < (cls n (qs ++ l) i q).card := by
  let A := exceptions k n t l p
  let D := exceptions k n t l q
  let seen := (qs.map Q.row).toFinset
  let del := A ∪ D ∪ seen ∪ u
  let U := light k n l \ del
  have big : b < U.card := by
    have a : A.card ≤ b := hp
    have d : D.card ≤ b := hq
    have sc : seen.card ≤ b := (List.toFinset_card_le _).trans (by simp [len])
    have h₁ := card_union_le A D
    have h₂ := card_union_le (A ∪ D) seen
    have h₃ := card_union_le (A ∪ D ∪ seen) u
    have h₄ := le_card_sdiff del (light k n l)
    have h₅ := manyLight (n := n) l budget
    have h₆ := s.rows
    have h₇ := s.room
    have h₈ := s.pos
    unfold U
    unfold del at *
    omega
  obtain ⟨i,hi,good⟩ := pickGood s (qs ++ l) U
    (fun _ h => (mem_filter.mp (mem_sdiff.mp h).1).1) big
  obtain ⟨lightI,out⟩ := mem_sdiff.mp hi
  simp only [del,mem_union,not_or] at out
  have clearI : i ∉ qs.map Q.row := fun h => out.1.2 (List.mem_toFinset.mpr h)
  obtain ⟨c,f⟩ := unaffected l qs i clearI
  have cp : t < (cls n l i p).card :=
    Nat.lt_of_not_ge (fun h => out.1.1.1 (mem_filter.mpr ⟨lightI,h⟩))
  have cq : t < (cls n l i q).card :=
    Nat.lt_of_not_ge (fun h => out.1.1.2 (mem_filter.mpr ⟨lightI,h⟩))
  have li := mem_filter.mp lightI
  refine ⟨i,mem_range.mp li.1,out.2,c.symm ▸ li.2,good,?_,?_⟩
  · simpa only [cls,f] using cp
  · simpa only [cls,f] using cq

def Fits (l : Log) (i p a : Nat) :=
  ∀ z ∈ l, z.row = i → z.data p = z.data a

theorem spare {l : Log} {i p n t : Nat} (big : t < (cls n l i p).card)
    (u : Finset Nat) (room : u.card ≤ t) :
    ∃ a, a < n ∧ a ∉ u ∧ Fits l i p a := by
  obtain ⟨a,ha,free⟩ := Finset.not_subset.mp (show ¬ cls n l i p ⊆ u from
    fun h => (Nat.not_le_of_lt big) ((card_le_card h).trans room))
  obtain ⟨mem,eq⟩ := mem_filter.mp ha
  exact ⟨a,mem_range.mp mem,free,signature eq⟩

/-- Matching pool names for any single pending record, with all earlier
    assignments excluded. Q.time stores the entirely independent pool mask. -/
theorem pool {k i : Nat} {l : Log} (hl : cost i l ≤ k) (U : Finset Nat)
    (many : 2^k < U.card) :
    ∃ a ∈ U, ∃ b ∈ U, a ≠ b ∧ ∀ z ∈ l, z.row = i → z.time a = z.time b := by
  have big : (range (2^k)).card < U.card := by simpa using many
  obtain ⟨a,ha,b,hb,ne,e⟩ := exists_ne_map_eq_of_card_lt_of_maps_to big
    (f := fun p => code Q.time i p l)
    (fun p _ => mem_range.mpr ((small Q.time i p l).trans_le
      (Nat.pow_le_pow_right (by decide) hl)))
  exact ⟨a,ha,b,hb,ne,signature e⟩

#print axioms parameters
#print axioms pickRow
#print axioms spare
#print axioms pool
end TwoUses
