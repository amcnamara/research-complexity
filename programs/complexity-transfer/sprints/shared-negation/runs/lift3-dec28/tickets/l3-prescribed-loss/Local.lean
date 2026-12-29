import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace LocalCost
open Finset
abbrev Word := Finset ℕ

/-- Local validity on an arbitrary finite coordinate set C. -/
def Avoid (A : Finset ℕ) (dest : ℕ → ℕ) (S : Finset Word) : Prop :=
  ∀ X ∈ S, ∀ Y ∈ S, ∀ i ∈ A, dest i ∈ X → dest i ∉ Y →
    (∀ p < i, p ∈ X ↔ p ∈ Y) →
    (∀ p < dest i, (p ∉ X ∧ p ∈ Y) ↔ p = i) → False

structure Test (C A : Finset ℕ) (dest : ℕ → ℕ) (S : Finset Word) : Prop where
  cover : S ⊆ C.powerset
  ends : ∀ i ∈ A, i < dest i ∧ i ∈ C ∧ dest i ∈ C ∧ dest i ∉ A
  diff : ∀ i ∈ A, ∀ j ∈ A, dest i = dest j → i = j
  ok : Avoid A dest S

variable {C A : Finset ℕ} {dest : ℕ → ℕ} {S : Finset Word}

def full (A : Finset ℕ) (dest : ℕ → ℕ) (X : Word) :=
  A.filter (fun i => i ∈ X ∧ dest i ∈ X)

open scoped Classical in
noncomputable def safe (S : Finset Word) (X : Word) :=
  X.filter (fun i => ∀ Y ∈ S, i ∉ Y → (∀ p < i, p ∈ X ↔ p ∈ Y) →
    X.erase i ⊆ Y → False)

theorem endpoint (test : Test C A dest S) {X : Word} (_hx : X ∈ S)
    {i : ℕ} (hi : i ∈ full A dest X) : i ∈ safe S X ∨ dest i ∈ safe S X := by
  obtain ⟨a,x,y⟩ := mem_filter.mp hi
  have lt := (test.ends i a).1
  by_cases h : ∃ Z ∈ S, dest i ∉ Z ∧ (∀ p < dest i, p ∈ X ↔ p ∈ Z)
  · obtain ⟨Z,hz,out,old⟩ := h
    left
    refine mem_filter.mpr ⟨x,?_⟩
    intro Y hy no same sub
    refine test.ok Y hy Z hz i a (sub (mem_erase.mpr ⟨lt.ne',y⟩)) out ?_ ?_
    · intro p hp
      rw [← same p hp, old p (lt_trans hp lt)]
    · intro p hp
      constructor
      · rintro ⟨miss,pz⟩
        by_cases eq : p = i
        · exact eq
        · exact False.elim (miss (sub (mem_erase.mpr ⟨eq,(old p hp).mpr pz⟩)))
      · rintro rfl
        exact ⟨no,(old _ lt).mp x⟩
  · right
    exact mem_filter.mpr ⟨y,fun Z hz no same _ => h ⟨Z,hz,no,same⟩⟩

theorem localCharge (test : Test C A dest S) {X : Word} (hx : X ∈ S) :
    (full A dest X).card ≤ (safe S X).card := by
  let pick := fun i => if i ∈ safe S X then i else dest i
  apply card_le_card_of_injOn pick
  · intro i hi
    unfold pick
    split
    · assumption
    · exact (endpoint test hx hi).resolve_left (by assumption)
  · intro i hi j hj eq
    have a := (mem_filter.mp hi).1
    have b := (mem_filter.mp hj).1
    unfold pick at eq
    split at eq <;> split at eq
    · exact eq
    · exact False.elim ((test.ends j b).2.2.2 (eq ▸ a))
    · exact False.elim ((test.ends i a).2.2.2 (eq.symm ▸ b))
    · exact test.diff i a j b eq

theorem absent {X : Word} {i : ℕ} (hi : i ∈ safe S X) : X.erase i ∉ S := by
  intro m
  apply (mem_filter.mp hi).2 (X.erase i) m (by simp) _ (Subset.refl _)
  intro p hp
  simp [mem_erase,hp.ne]

theorem collide {X Y : Word} {i j : ℕ} (hy : Y ∈ S)
    (hi : i ∈ safe S X) (lt : i < j) (eq : X.erase i = Y.erase j) : False := by
  refine (mem_filter.mp hi).2 Y hy ?_ ?_ (eq ▸ erase_subset j Y)
  · intro m
    have bad : i ∈ Y.erase j := mem_erase.mpr ⟨lt.ne,m⟩
    rw [← eq] at bad
    simp at bad
  · intro p hp
    have h : p ∈ X.erase i ↔ p ∈ Y.erase j := by rw [eq]
    simpa [mem_erase,hp.ne,(lt_trans hp lt).ne] using h

theorem recover {X Y : Word} {i j : ℕ} (hx : X ∈ S) (hy : Y ∈ S)
    (hi : i ∈ safe S X) (hj : j ∈ safe S Y)
    (eq : X.erase i = Y.erase j) : X = Y ∧ i = j := by
  rcases lt_trichotomy i j with l|e|r
  · exact False.elim (collide hy hi l eq)
  · subst j
    exact ⟨by rw [← insert_erase (mem_filter.mp hi).1, eq, insert_erase (mem_filter.mp hj).1],rfl⟩
  · exact False.elim (collide hx hj r eq.symm)

theorem shadow (test : Test C A dest S) :
    ∑ X ∈ S, ((full A dest X).card + 1) ≤ C.powerset.card := by
  let pay := fun X : Word => (safe S X).image X.erase
  have disj : Set.PairwiseDisjoint (S : Set Word) pay := by
    intro X hx Y hy ne
    rw [Function.onFun,disjoint_left]
    intro W x y
    obtain ⟨i,hi,rfl⟩ := mem_image.mp x
    obtain ⟨j,hj,eq⟩ := mem_image.mp y
    exact ne (recover hx hy hi hj eq.symm).1
  have clear : Disjoint (S.biUnion pay) S := by
    rw [disjoint_left]
    intro W h
    obtain ⟨X,_,x⟩ := mem_biUnion.mp h
    obtain ⟨i,hi,rfl⟩ := mem_image.mp x
    exact absent hi
  have sub : S.biUnion pay ⊆ C.powerset := by
    intro W h
    obtain ⟨X,hx,x⟩ := mem_biUnion.mp h
    obtain ⟨i,_,rfl⟩ := mem_image.mp x
    exact mem_powerset.mpr ((erase_subset _ _).trans (mem_powerset.mp (test.cover hx)))
  have cap := card_le_card (union_subset sub test.cover)
  rw [card_union_of_disjoint clear,card_biUnion disj] at cap
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,Nat.cast_id,Nat.mul_one]
  refine (Nat.add_le_add_right (sum_le_sum ?_) _).trans cap
  intro X hx
  have inject : Set.InjOn X.erase (safe S X : Set ℕ) :=
    fun _ hi _ hj eq => (recover hx hx hi hj eq).2
  unfold pay
  rw [card_image_of_injOn inject]
  exact localCharge test hx

/-- Force both bits on. By disjointness at most one new pair is full. -/
theorem force (test : Test C A dest S) {i : ℕ} (a : i ∈ A) (X : Word) :
    full A dest (insert i (insert (dest i) X)) ⊆ insert i (full A dest X) := by
  intro j hj
  obtain ⟨b,p,q⟩ := mem_filter.mp hj
  by_cases eq : j = i
  · exact mem_insert.mpr (Or.inl eq)
  have ne : j ≠ dest i := fun h => (test.ends i a).2.2.2 (h ▸ b)
  have ne' : dest j ≠ i := fun h => (test.ends j b).2.2.2 (h.symm ▸ a)
  have ne'' : dest j ≠ dest i := fun e => eq (test.diff j b i a e)
  simp only [mem_insert, eq, ne, ne', ne'', false_or] at p q
  exact mem_insert.mpr (Or.inr (mem_filter.mpr ⟨b,p,q⟩))

theorem four (test : Test C A dest S) {i : ℕ} (a : i ∈ A) (h : ℕ) :
    (S.filter (fun X => (full A dest X).card ≤ h)).card ≤
      ((C.powerset.filter (fun X => (full A dest X).card ≤ h+1)).filter
        (fun X => i ∈ full A dest X)).card * 4 := by
  let short := S.filter (fun X => (full A dest X).card ≤ h)
  let rows := C.powerset.filter (fun X => (full A dest X).card ≤ h+1)
  let target := rows.filter (fun X => i ∈ full A dest X)
  let bits : Finset ℕ := {i,dest i}
  let data := fun X : Word => (insert i (insert (dest i) X), X ∩ bits)
  have bound : short.card ≤ (target ×ˢ bits.powerset).card := by
    apply card_le_card_of_injOn data
    · intro X hx
      obtain ⟨m,l⟩ := mem_filter.mp hx
      obtain ⟨_,f,g,_⟩ := test.ends i a
      have size := (card_le_card (force test a X)).trans (card_insert_le _ _)
      refine mem_product.mpr ⟨mem_filter.mpr ⟨mem_filter.mpr ⟨?_,?_⟩,?_⟩,
        mem_powerset.mpr inter_subset_right⟩
      · exact mem_powerset.mpr (insert_subset_iff.mpr ⟨f,insert_subset_iff.mpr
          ⟨g,mem_powerset.mp (test.cover m)⟩⟩)
      · exact size.trans (Nat.add_le_add_right l 1)
      · exact mem_filter.mpr ⟨a,by simp [data],by simp [data]⟩
    · intro X _ Y _ eq
      have first := congrArg Prod.fst eq
      have second := congrArg Prod.snd eq
      change insert i (insert (dest i) X) = insert i (insert (dest i) Y) at first
      change X ∩ bits = Y ∩ bits at second
      ext p
      by_cases pin : p ∈ bits
      · have m : p ∈ X ∩ bits ↔ p ∈ Y ∩ bits := by rw [second]
        simpa [pin] using m
      · have m : p ∈ insert i (insert (dest i) X) ↔
            p ∈ insert i (insert (dest i) Y) := by rw [first]
        simp only [bits,mem_insert,mem_singleton,not_or] at pin
        simpa [pin.1,pin.2] using m
  have neq := (test.ends i a).1.ne
  have two : bits.card = 2 := by simp [bits,neq]
  rw [card_product,card_powerset,two] at bound
  exact bound

theorem shortCount (test : Test C A dest S) (h : ℕ) :
    A.card * (S.filter (fun X => (full A dest X).card ≤ h)).card ≤
      C.powerset.card * ((h+1) * 4) := by
  let rows := C.powerset.filter (fun X => (full A dest X).card ≤ h+1)
  have hits : (∑ i ∈ A, (rows.filter (fun X => i ∈ full A dest X)).card) =
      ∑ X ∈ rows, (full A dest X).card := by
    simp only [card_filter]
    rw [sum_comm]
    apply sum_congr rfl
    intro X _
    unfold full
    rw [card_filter]
    apply sum_congr rfl
    intro i hi
    simp [hi]
  have bound := sum_le_sum (s := A) (fun i hi => four test hi h)
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,← sum_mul,hits] at bound
  have rowBound := sum_le_card_nsmul rows (fun X => (full A dest X).card) (h+1)
    (fun _ m => (mem_filter.mp m).2)
  rw [nsmul_eq_mul,Nat.cast_id] at rowBound
  have c : rows.card ≤ C.powerset.card := card_le_card (filter_subset _ _)
  rw [← Nat.mul_assoc C.powerset.card]
  exact bound.trans (Nat.mul_le_mul_right _ (rowBound.trans (Nat.mul_le_mul_right _ c)))

theorem compare (S : Finset Word) (H : Word → ℕ) :
    S.card^2 ≤ 2 * ∑ X ∈ S, (S.filter (fun Y => H Y ≤ H X)).card := by
  have inequality : ∀ X Y : Word, 1 ≤ (if H Y ≤ H X then 1 else 0 : ℕ) +
      (if H X ≤ H Y then 1 else 0 : ℕ) := by
    intro X Y
    split_ifs <;> omega
  have total := sum_le_sum (s := S) (fun X _ =>
      sum_le_sum (s := S) (fun Y _ => inequality X Y))
  simp only [sum_const,nsmul_eq_mul,Nat.cast_id,Nat.mul_one,sum_add_distrib] at total
  rw [sum_comm (f := fun X Y => if H X ≤ H Y then (1:ℕ) else 0)] at total
  simp only [card_filter]
  rw [sq,two_mul]
  exact total

theorem linear (test : Test C A dest S) :
    (A.card+1) * S.card^2 ≤ 9 * C.powerset.card^2 := by
  have x := sum_le_sum (s := S) (fun X _ => shortCount test (full A dest X).card)
  simp only [← mul_sum, ← sum_mul] at x
  have y := (Nat.mul_le_mul_left A.card
    (compare S (fun X => (full A dest X).card)))
  have bound := Nat.mul_le_mul_right 4 (shadow test)
  have z := (Nat.mul_le_mul_left 2 (x.trans
    (Nat.mul_le_mul_left C.powerset.card bound)))
  have sub := Nat.pow_le_pow_left (card_le_card test.cover) 2
  calc
    _ = A.card*S.card^2 + S.card^2 := by ring
    _ ≤ 2*(C.powerset.card * (C.powerset.card * 4)) + C.powerset.card^2 := by
      apply Nat.add_le_add _ sub
      rw [Nat.mul_left_comm] at y
      exact y.trans z
    _ = _ := by ring

/-- Equal remaining bits cannot leave both opposite one-bit patterns. -/
theorem noSwap (test : Test C A dest S) {i : ℕ} (a : i ∈ A)
    {X Y : Word} (x : X ∈ S) (y : Y ∈ S)
    (eq : ∀ p, p ≠ i → p ≠ dest i → (p ∈ X ↔ p ∈ Y))
    (zero : i ∉ X) (one : i ∈ Y) (up : dest i ∈ X) (down : dest i ∉ Y) : False := by
  have lt := (test.ends i a).1
  apply test.ok X x Y y i a up down
  · intro p l
    exact eq p l.ne (lt_trans l lt).ne
  · intro p l
    by_cases e : p = i
    · subst p
      simp [zero,one]
    · have m := eq p e l.ne
      simp [m,e]

def weight (i j : ℕ) (X : Word) : ℕ := (if i ∈ X then 1 else 0) + (if j ∈ X then 1 else 0)

theorem onePair (test : Test C A dest S) {i : ℕ} (a : i ∈ A) :
    4*S.card ≤ 3*C.powerset.card := by
  obtain ⟨lt,ci,cj,_⟩ := test.ends i a
  let rest := (C.erase i).erase (dest i)
  let data := fun X : Word => (X ∩ rest, weight i (dest i) X)
  have bound : S.card ≤ (rest.powerset ×ˢ range 3).card := by
    apply card_le_card_of_injOn data
    · intro X _
      refine mem_product.mpr ⟨mem_powerset.mpr inter_subset_right,mem_range.mpr ?_⟩
      change weight i (dest i) X < 3
      unfold weight
      split_ifs <;> decide
    · intro X x Y y same
      have agree := congrArg Prod.fst same
      have count := congrArg Prod.snd same
      change X ∩ rest = Y ∩ rest at agree
      change weight i (dest i) X = weight i (dest i) Y at count
      have eq : ∀ p, p ≠ i → p ≠ dest i → (p ∈ X ↔ p ∈ Y) := by
        intro p pi pj
        have m : p ∈ X ∩ rest ↔ p ∈ Y ∩ rest := by rw [agree]
        by_cases pc : p ∈ C
        · simpa [rest,pj,pi,pc] using m
        · have xx : p ∉ X := fun h => pc (mem_powerset.mp (test.cover x) h)
          have yy : p ∉ Y := fun h => pc (mem_powerset.mp (test.cover y) h)
          simp [xx,yy]
      have no := noSwap test a x y eq
      have rev := noSwap test a y x (fun p h u => (eq p h u).symm)
      have both : (i ∈ X ↔ i ∈ Y) ∧ (dest i ∈ X ↔ dest i ∈ Y) := by
        unfold weight at count
        split_ifs at count <;> simp_all
      ext p
      by_cases e : p = i
      · subst p; exact both.1
      by_cases f : p = dest i
      · subst p; exact both.2
      exact eq p e f
  have cm : dest i ∈ C.erase i := mem_erase.mpr ⟨lt.ne',cj⟩
  have cm1 := card_pos.mpr (show C.Nonempty from ⟨i,ci⟩)
  have cm2 := card_pos.mpr (show (C.erase i).Nonempty from ⟨dest i,cm⟩)
  have restSize : C.card = rest.card+2 := by
    unfold rest
    rw [card_erase_of_mem cm, card_erase_of_mem ci]
    rw [card_erase_of_mem ci] at cm2
    omega
  rw [card_product,card_powerset,card_range] at bound
  rw [card_powerset,restSize,pow_add]
  omega

theorem toPower (r m n : ℕ) (pos : 0 < r)
    (one : 4*m ≤ 3*n) (many : r*m^2 ≤ 9*n^2) :
    r*m^10 ≤ n^10 := by
  by_cases small : r ≤ 16
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < 4^10 by decide)
    calc
      4^10 * (r*m^10) = r*(4*m)^10 := by ring
      _ ≤ 16*(3*n)^10 := Nat.mul_le_mul small (Nat.pow_le_pow_left one _)
      _ = (16*3^10)*n^10 := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ (by decide)
  · have cost : 9^5 ≤ r^4 := (show 9^5 ≤ 16^4 by decide).trans
      (Nat.pow_le_pow_left (by omega) _)
    apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := 4) pos)
    calc
      r^4 * (r*m^10) = (r*m^2)^5 := by ring
      _ ≤ (9*n^2)^5 := Nat.pow_le_pow_left many _
      _ = 9^5*n^10 := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ cost

theorem interval (test : Test C A dest S) :
    (A.card+1) * S.card^10 ≤ (2^C.card)^10 := by
  rw [← card_powerset]
  by_cases ha : A.Nonempty
  · obtain ⟨i,hi⟩ := ha
    exact toPower _ _ _ (Nat.succ_pos _) (onePair test hi) (linear test)
  · rw [not_nonempty_iff_eq_empty.mp ha,card_empty,zero_add,one_mul]
    exact Nat.pow_le_pow_left (card_le_card test.cover) _

#print axioms shadow
#print axioms four
#print axioms shortCount
#print axioms linear
#print axioms onePair
#print axioms toPower
#print axioms interval
end LocalCost
