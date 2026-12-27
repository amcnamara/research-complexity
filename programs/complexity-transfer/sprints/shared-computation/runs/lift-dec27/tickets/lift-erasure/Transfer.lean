import Std

/- A row has many allowed encodings. The old column is common to all of
   them. One message from the column side specifies the deleted positions.
   Within that class the row chooses an encoding independently of the column. -/
namespace Erasure

structure Cover (V : Type) {A B P : Type} (R : A → B → P → Prop) where
  row : V → A → Prop
  col : V → B → Prop
  root : V
  topRow : ∀ a, row root a
  topCol : ∀ b, col root b
  rank : V → Nat
  step : ∀ u, (∃ p, ∀ a b, row u a → col u b → R a b p) ∨
    ∃ v w, rank v < rank u ∧ rank w < rank u ∧
      ∀ a b, row u a → col u b →
        (row v a ∧ col v b) ∨ (row w a ∧ col w b)

variable {n : Nat} {A B P K V T : Type}

abbrev Node (n : Nat) (V : Type) := Fin n ⊕ (Fin (n+1) × V)

def entry (r : V) (i : Fin (n+1)) : Node n V :=
  if h : i.val < n then .inl ⟨i.val,h⟩ else .inr (i,r)

def depth (d : V → Nat) (r : V) : Node n V → Nat
  | .inl i => d r + (n - i.val)
  | .inr (_,v) => d v

theorem goesDown (d : V → Nat) (r : V) (i : Fin n) :
    depth d r (entry r i.succ) < depth d r (Sum.inl i) := by
  unfold entry
  split <;> simp [depth] <;> omega

/-- n internal split nodes and n+1 disjoint copies of V. The last
    branch enters a copy directly. n=0 also works. -/
def gather
    (msg : B → Fin (n+1)) (pick : Fin (n+1) → A → T)
    (R : A → B → K → Prop) (S : (A × T) → B → P → Prop)
    (decode : P → K)
    (ok : ∀ a b p, S (a,pick (msg b) a) b p → R a b (decode p))
    (D : Cover V S) : Cover (Node n V) R where
  row u a := match u with
    | .inl _ => True
    | .inr (i,v) => D.row v (a,pick i a)
  col u b := match u with
    | .inl j => j.val ≤ (msg b).val
    | .inr (i,v) => msg b = i ∧ D.col v b
  root := entry D.root 0
  topRow := by
    intro a
    unfold entry
    by_cases test : (0 : Fin (n+1)).val < n
    · rw [dif_pos test]; trivial
    · rw [dif_neg test]; exact D.topRow _
  topCol := by
    intro b
    unfold entry
    by_cases test : (0 : Fin (n+1)).val < n
    · rw [dif_pos test]; exact Nat.zero_le _
    · rw [dif_neg test]
      refine ⟨Fin.ext ?_, D.topCol _⟩
      simp at test ⊢
      omega
  rank := depth D.rank D.root
  step := by
    rintro (i | ⟨i,v⟩)
    · right
      refine ⟨Sum.inr (i.castSucc,D.root), entry D.root i.succ, ?_,
        goesDown D.rank D.root i, ?_⟩
      · simp [depth]
        omega
      intro a b _ hb
      change i.val ≤ (msg b).val at hb
      by_cases h : msg b = i.castSucc
      · exact Or.inl ⟨D.topRow _,h,D.topCol _⟩
      right
      have hne : (msg b).val ≠ i.val := fun he => h (Fin.ext he)
      unfold entry
      by_cases test : i.succ.val < n
      · rw [dif_pos test]
        exact ⟨True.intro,by change i.val+1 ≤ (msg b).val; omega⟩
      · rw [dif_neg test]
        refine ⟨D.topRow _,Fin.ext ?_,D.topCol _⟩
        simp at test ⊢
        omega
    · rcases D.step v with ⟨p,hp⟩ | ⟨v₁,v₂,h₁,h₂,h⟩
      · left
        refine ⟨decode p,?_⟩
        rintro a b ha ⟨he,hb⟩
        apply ok
        rw [he]
        exact hp _ b ha hb
      · right
        refine ⟨Sum.inr (i,v₁), Sum.inr (i,v₂), h₁, h₂, ?_⟩
        rintro a b ha ⟨he,hb⟩
        rcases h _ b ha hb with ⟨ha',hb'⟩ | ⟨ha',hb'⟩
        · exact Or.inl ⟨ha',he,hb'⟩
        · exact Or.inr ⟨ha',he,hb'⟩

def directed (X : A → T → P → Prop) (Y : B → P → Prop)
    (a : A × T) (b : B) (p : P) := X a.1 a.2 p ∧ ¬ Y b p

/-- Losses need only lie within the announced mask. No promise of
    injectivity of the encoding, or of a product after restriction. -/
noncomputable def recover (R : A → B → K → Prop) (decode : P → K)
    (X : A → T → P → Prop) (Y Z : B → P → Prop)
    (msg : B → Fin (n+1)) (mask : Fin (n+1) → P → Prop)
    (before : ∀ a t b p, X a t p → ¬ Y b p → R a b (decode p))
    (loss : ∀ b p, Y b p → ¬ Z b p → mask (msg b) p)
    (avoid : ∀ i a, ∃ t, ∀ p, mask i p → ¬ X a t p)
    (D : Cover V (directed X Z)) : Cover (Node n V) R := by
  let pick := fun i a => Classical.choose (avoid i a)
  apply gather msg pick R (directed X Z) decode _ D
  rintro a b p ⟨hx,hz⟩
  refine before a (pick (msg b) a) b p hx (fun hy => ?_)
  exact Classical.choose_spec (avoid (msg b) a) p (loss b p hy hz) hx

/- Equal weights, allowing repeated encodings in the sample list. -/
def count (xs : List T) (f : T → Nat) := (xs.map f).sum

theorem swap (xs : List T) (ps : List P) (f : T → P → Nat) :
    count xs (fun t => count ps (f t)) =
    count ps (fun p => count xs (fun t => f t p)) := by
  have add (u v : P → Nat) :
      count ps (fun p => u p + v p) = count ps u + count ps v := by
    induction ps with
    | nil => rfl
    | cons a l ih =>
      simp [count] at ih ⊢
      omega
  induction xs with
  | nil =>
    clear add
    change 0 = count ps (fun _ => 0)
    induction ps with
    | nil => rfl
    | cons a l ih =>
      simp [count] at ih ⊢
      exact ih
  | cons t l ih =>
    have h := add (f t) (fun p => count l (fun i => f i p))
    simp [count] at ih h ⊢
    rw [ih]
    exact h.symm

theorem lower (xs : List T) (f : T → Nat) (h : ∀ t ∈ xs, 1 ≤ f t) :
    xs.length ≤ count xs f := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons a l ih =>
    have ha := h a (by simp)
    specialize ih (fun t ht => h t (by simp [ht]))
    simp [count] at ih ⊢
    omega

theorem upper (xs : List T) (f : T → Nat) (b : Nat) (h : ∀ t ∈ xs, f t ≤ b) :
    count xs f ≤ xs.length*b := by
  induction xs with
  | nil => simp [count]
  | cons a l ih =>
    have ha := h a (by simp)
    specialize ih (fun t ht => h t (by simp [ht]))
    simp [count,Nat.add_mul] at ih ⊢
    omega

theorem positive (ps : List P) (f : P → Bool) (p : P)
    (hp : p ∈ ps) (h : f p = true) :
    1 ≤ count ps (fun j => (f j).toNat) := by
  induction ps with
  | nil => contradiction
  | cons a l ih =>
    rcases List.mem_cons.mp hp with he | he
    · subst a; simp [count,h]
    · specialize ih he
      simp [count] at ih ⊢
      omega

theorem avoidSmall (xs : List T) (ps : List P) (hit : T → P → Bool) (b : Nat)
    (rare : ∀ p ∈ ps, count xs (fun t => (hit t p).toNat) ≤ b)
    (few : ps.length*b < xs.length) :
    ∃ t, ∀ p ∈ ps, hit t p ≠ true := by
  apply Classical.byContradiction
  intro bad
  let f := fun t p => (hit t p).toNat
  have h : ∀ t ∈ xs, 1 ≤ count ps (f t) := by
    intro t _
    apply Classical.byContradiction
    intro h0
    exact bad ⟨t,fun p hp he => h0 (positive ps (hit t) p hp he)⟩
  have l := lower xs _ h
  rw [swap xs ps f] at l
  exact Nat.not_le_of_gt few (Nat.le_trans l (upper ps _ b rare))

#print axioms goesDown
#print axioms gather
#print axioms recover
#print axioms avoidSmall

end Erasure
