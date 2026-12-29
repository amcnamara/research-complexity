import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

/-! The exact-three colour test, directly from the two compositions. -/
namespace Three
open Finset
open scoped Classical
noncomputable section
abbrev Bits (I : Type) := I → Bool
def zero : Bits I := fun _ => false
def plus {I : Type} (x y : Bits I) : Bits I := fun i => x i ^^ y i

variable {I : Type} [Fintype I] (S P : Bits I → Bits I)

def tail (x : Bits I) := P (S x) = x
def head (x : Bits I) := S (P x) = x
def source (x : Bits I) := tail S P x ∧ ¬head S P x
def sink (x : Bits I) := head S P x ∧ ¬tail S P x
def endpt (x : Bits I) := x ≠ zero ∧ (source S P x ∨ sink S P x)
def answers : Finset (Bits I) := univ.filter (endpt S P)

def affine (f : Bits I → Bits I) := ∀ x y z,
  f (plus (plus x y) z) = plus (plus (f x) (f y)) (f z)

def unary (f : Bits I → Bits I) :=
  ∀ i, (∃ b, ∀ x, f x i = b) ∨ ∃ j b, ∀ x, f x i = (b ^^ x j)

omit [Fintype I] in
theorem unary_affine (f : Bits I → Bits I) (h : unary f) : affine f := by
  intro x y z
  funext i
  rcases h i with ⟨b,hb⟩|⟨j,b,hb⟩
  · simp [plus, hb]
  · simp only [plus, hb]
    cases b <;> cases x j <;> cases y j <;> cases z j <;> rfl

theorem counts (valid : source S P zero) (three : (answers S P).card = 3) :
    (univ.filter (source S P)).card = 2 ∧ (univ.filter (sink S P)).card = 2 := by
  let A := univ.filter (tail S P)
  let B := univ.filter (head S P)
  have equal : A.card = B.card := by
    apply card_bij (fun x _ => S x)
    · intro x hx
      exact mem_filter.mpr ⟨mem_univ _, congrArg S (mem_filter.mp hx).2⟩
    · intro a ha b hb e
      have ea : P (S a) = a := (mem_filter.mp ha).2
      have eb : P (S b) = b := (mem_filter.mp hb).2
      exact ea.symm.trans ((congrArg P e).trans eb)
    · intro b hb
      have eb : S (P b) = b := (mem_filter.mp hb).2
      exact ⟨P b, mem_filter.mpr ⟨mem_univ _, congrArg P eb⟩, eb⟩
  have X : univ.filter (source S P) = A \ B := by ext; simp [source, A, B]
  have Y : univ.filter (sink S P) = B \ A := by ext; simp [sink, A, B]
  have union : insert zero (answers S P) = (A \ B) ∪ (B \ A) := by
    rw [← X, ← Y]
    ext a
    by_cases e : a = zero
    · simp [e, valid]
    · simp [answers, endpt, e]
  have ds : Disjoint (A \ B) (B \ A) := by
    rw [Finset.disjoint_left]
    exact fun _ ha hb => (mem_sdiff.mp ha).2 (mem_sdiff.mp hb).1
  have total := congrArg Finset.card union
  rw [card_insert_of_not_mem (by simp [answers, endpt]), three, card_union_of_disjoint ds] at total
  have l := card_sdiff_add_card_inter A B
  have r := card_sdiff_add_card_inter B A
  rw [Finset.inter_comm B A] at r
  rw [X,Y]
  omega

omit [Fintype I] in
theorem fixed_add (af : affine S) (ag : affine P) {x y z : Bits I}
    (a : tail S P x) (b : tail S P y) (c : tail S P z) :
    tail S P (plus (plus x y) z) := by
  unfold tail at *
  rw [af, ag, a, b, c]

omit [Fintype I] in
theorem cancel (x y : Bits I) : plus x (plus x y) = y := by
  funext i
  simp [plus]

omit [Fintype I] in
theorem rotate (x y : Bits I) : plus (plus x y) x = y := by
  funext i
  simp only [plus]
  cases x i <;> cases y i <;> rfl

omit [Fintype I] in
theorem add0 (x : Bits I) : plus x zero = x := by funext i; simp [plus, zero]

omit [Fintype I] in
theorem ne_add {x y : Bits I} (ne : y ≠ zero) : plus x y ≠ x := by
  intro e
  apply ne
  rw [← cancel x y, e]
  funext i
  simp [plus, zero]

theorem common (af : affine S) (ag : affine P) (valid : source S P zero)
    (three : (answers S P).card = 3) (i : I) (b : Bool)
    (same : ∀ v, endpt S P v → v i = b)
    (x : Bits I) (tx : tail S P x) (hx : head S P x) : b = false := by
  obtain ⟨ns, nk⟩ := counts S P valid three
  obtain ⟨s, t, ne, pair⟩ := card_eq_two.mp ns
  have two (a : Bits I) : source S P a ↔ a = s ∨ a = t := by
    have h : source S P a ↔ a ∈ univ.filter (source S P) := by simp
    rw [h, pair]; simp
  have nz : ∃ z, z ≠ zero ∧ source S P z ∧ ∀ w, source S P w → w = zero ∨ w = z := by
    rcases (two zero).mp valid with e|e
    · subst s
      exact ⟨t, Ne.symm ne, (two t).mpr (Or.inr rfl), fun w => (two w).mp⟩
    · subst t
      exact ⟨s, ne, (two s).mpr (Or.inl rfl), fun w h => ((two w).mp h).symm⟩
  obtain ⟨z,nz,sz,src⟩ := nz
  have rt : tail S P (plus x z) := by
    have h := fixed_add S P af ag tx sz.1 valid.1
    rwa [add0] at h
  have rh : head S P (plus x z) := by
    apply Classical.byContradiction
    intro h
    rcases src _ ⟨rt,h⟩ with e|e
    · have eq := cancel x z
      rw [e, add0] at eq
      exact sz.2 (eq ▸ hx)
    · have eq := rotate x z
      rw [e] at eq
      have ex : x = zero := by
        have l := cancel z x
        rw [eq] at l
        exact l.symm.trans (by funext j; simp [plus,zero])
      exact valid.2 (ex ▸ hx)
  obtain ⟨a,d,_,pair'⟩ := card_eq_two.mp nk
  have sa : sink S P a := (mem_filter.mp (show a ∈ univ.filter (sink S P) by simp [pair'])).2
  have eq : plus (plus x (plus x z)) a = plus a z := by
    rw [cancel]
    funext j
    exact Bool.xor_comm _ _
  have move : head S P (plus a z) := by
    rw [← eq]
    exact fixed_add P S ag af hx rh sa.1
  have outside : ¬ tail S P (plus a z) := by
    intro t'
    have t := fixed_add S P af ag tx rt t'
    have add : plus a z = plus z a := by funext j; exact Bool.xor_comm _ _
    rw [cancel, add, cancel] at t
    exact sa.2 t
  have mark (v : Bits I) (s : sink S P v) : v i = b := by
    apply same
    exact ⟨fun e => valid.2 (e ▸ s.1), Or.inr s⟩
  have za := same z ⟨nz, Or.inl sz⟩
  have ca := mark a sa
  have cb := mark _ ⟨move,outside⟩
  simp [plus, za, ca] at cb
  exact cb

theorem rule (us : unary S) (up : unary P)
    (p0 : P zero = zero) (nz : S zero ≠ zero) (pu : P (S zero) = zero)
    (three : (answers S P).card = 3) (i : I) (b : Bool)
    (same : ∀ v, endpt S P v → v i = b) :
    b = if P (S (S zero)) = S zero then false else S zero i := by
  have valid : source S P zero := ⟨pu, fun e => nz ((congrArg S p0).symm.trans e)⟩
  have hd : head S P (S zero) := congrArg S pu
  split
  next e => exact common S P (unary_affine _ us) (unary_affine _ up) valid three i b same _ e hd
  next e => exact (same _ ⟨nz, Or.inr ⟨hd, e⟩⟩).symm

#print axioms counts
#print axioms common
#print axioms rule
end
end Three
