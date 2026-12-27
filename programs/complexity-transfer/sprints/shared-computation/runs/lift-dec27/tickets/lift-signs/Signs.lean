import Std

/- Atoms pair two falsifying tests *at one common position*. A permutation
   permutes paired positions once. Thus no rule renames just one signing. -/
namespace TwoSigns

structure Cell where
  var : Nat
  left : Bool
  right : Bool

def Cold (hot : Nat) (x : Cell) : Prop :=
  x.var ≠ hot ∧ x.left = x.right

def flip (x : Cell) : Cell := ⟨x.var,!x.left,!x.right⟩

theorem flip_cold {i : Nat} {x : Cell} (h : Cold i x) : Cold i (flip x) :=
  ⟨h.1,congrArg Bool.not h.2⟩

/-- In violation notation the four descendants require the pad words
    00, 01, 10, 11 respectively. The first and second old tests are cold.
    The third may have opposite signs in the two copies. -/
inductive Pads (hot : Nat) : List Cell → List Cell → Prop where
  | perm {a b} : a.Perm b → Pads hot a b
  | pad {x y u v} (z) : Cold hot x → Cold hot y → Cold hot u → Cold hot v →
      Pads hot [x,y,z] [flip u,flip v,z, flip u,v,y, u,flip v,x, u,v,x]
  | append {a b c d} : Pads hot a b → Pads hot c d → Pads hot (a ++ c) (b ++ d)
  | trans {a b c} : Pads hot a b → Pads hot b c → Pads hot a c

def price (w : Cell → Nat) (l : List Cell) := (l.map w).sum

private theorem joined (w : Cell → Nat) (l r : List Cell) :
    price w (l ++ r) = price w l + price w r := by
  induction l with
  | nil => simp [price]
  | cons a l ih =>
    simp [price] at ih
    simp [price,ih,Nat.add_assoc]

private theorem shuffled (w : Cell → Nat) {a b : List Cell} (p : a.Perm b) :
    price w a = price w b := by
  induction p with
  | nil => rfl
  | cons x _ ih => simp [price] at ih; simp [price,ih]
  | swap x y xs => simp [price,Nat.add_left_comm]
  | trans _ _ ha hb => exact ha.trans hb

theorem conservation {i : Nat} (w : Cell → Nat) (zero : ∀ x, Cold i x → w x = 0)
    {a b} (h : Pads i a b) : price w a = price w b := by
  induction h with
  | perm hp => exact shuffled w hp
  | pad z hx hy hu hv =>
    simp [price,zero _ hx,zero _ hy,zero _ hu,zero _ hv,
      zero _ (flip_cold hu),zero _ (flip_cold hv)]
  | append _ _ ha hb => rw [joined,joined,ha,hb]
  | trans _ _ ha hb => exact ha.trans hb

def heads (i : Nat) : List Cell :=
  [⟨i,true,false⟩, ⟨i,false,true⟩, ⟨i,false,false⟩, ⟨i,true,true⟩]

def change (x : Cell) := if x.left = x.right then 0 else 1
def used (i : Nat) (x : Cell) := if x.var = i then 1 else 0
def which (i : Nat) (l r : Bool) (x : Cell) :=
  if x.var = i ∧ x.left = l ∧ x.right = r then 1 else 0

private theorem count {i : Nat} {rest final : List Cell}
    (stable : ∀ x ∈ rest, Cold i x) (h : Pads i (heads i ++ rest) final)
    (w : Cell → Nat) (zero : ∀ x, Cold i x → w x = 0) :
    price w final = price w (heads i) := by
  have aux (l : List Cell) (hl : ∀ x ∈ l, Cold i x) : price w l = 0 := by
    induction l with
    | nil => rfl
    | cons a l ih =>
      have hw := zero a (hl a (by simp))
      have tail := ih (fun x hx => hl x (by simp [hx]))
      simp [price] at tail
      simp [price,hw,tail]
  rw [← conservation w zero h]
  rw [joined,aux rest stable,Nat.add_zero]

theorem distance {i : Nat} {rest final : List Cell}
    (stable : ∀ x ∈ rest, Cold i x) (h : Pads i (heads i ++ rest) final) :
    price change final = 2 ∧ price (used i) final = 4 ∧
    ∀ l r, price (which i l r) final = 1 := by
  refine ⟨?_,?_,?_⟩
  · rw [count stable h change (fun x hx => by simp [change,hx.2])]
    simp [price,heads,change]
  · rw [count stable h (used i) (fun x hx => by simp [used,hx.1])]
    simp [price,heads,used]
  · intro l r
    rw [count stable h (which i l r) (fun x hx => by simp [which,hx.1])]
    cases l <;> cases r <;> simp [price,heads,which]

/-- x,y,z are violations of old literal tests, not truth values.
    Filling the new bits by !x,!y uses neither value of z. -/
def fails (x y z u v : Bool) : Bool :=
  if u then x else if v then y else z

theorem common_fill (x y z : Bool) :
    fails x y z (!x) (!y) = (x && y && z) := by
  cases x <;> cases y <;> rfl

theorem descends (x y z u v : Bool) (h : (x && y && z) = true) :
    fails x y z u v = true := by
  cases x <;> cases y <;> cases z <;> cases u <;> cases v <;> simp_all [fails]

/-- One differing literal makes the old private word a satisfying word. -/
theorem one_change {I C A : Type} (scope : C → A → I) (s t : C → A → Bool)
    (c : C) (j : A) (outside : ∀ d, d ≠ c → ∀ k, s d k = t d k)
    (opposite : s c j ≠ t c j) (z : I → Bool)
    (privateWord : ∀ d, (∀ k, z (scope d k) = s d k) ↔ d = c) :
    ∀ d, ¬ ∀ k, z (scope d k) = t d k := by
  intro d hd
  by_cases e : d = c
  · subst d
    exact opposite (((privateWord c).mpr rfl j).symm.trans (hd j))
  · exact e ((privateWord d).mp (fun k => (hd k).trans (outside d e k).symm))

#print axioms distance
#print axioms common_fill
#print axioms descends
#print axioms one_change
end TwoSigns
