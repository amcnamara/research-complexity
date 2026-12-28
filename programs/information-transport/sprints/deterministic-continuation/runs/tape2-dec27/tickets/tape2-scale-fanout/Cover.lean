import Std

/-!
Proof trees after unfolding a fixed graph. Shared original pins retain
the same label at every occurrence. A mask is one decision per label.
-/

namespace TerminalCover

inductive Expr (I K : Type)
  | raw (i : I)
  | pin (e : K) (g : Expr I K)
  | inv (g : Expr I K)
  | join (b : Bool) (l r : Expr I K)
-- join true is OR, join false is AND.

variable {I K : Type} {x : I → Bool} {m n k : K → Bool}
         {t : Expr I K} {b : Bool} {L : List I} {V : List (K × Expr I K)}
         {permit : K → Bool → Prop}

def val (x : I → Bool) (m k : K → Bool) : Expr I K → Bool
  | .raw i => x i
  | .pin e g => if m e then k e else val x m k g
  | .inv g => !(val x m k g)
  | .join b l r => if val x m k l = b then b else val x m k r

/-- Request a bit, retaining the primary indices and the visited pins
    with their source expressions. The last two rules may be applied
    independently at different occurrences when permit is unrestricted. -/
inductive Proof (x : I → Bool) (k : K → Bool) (permit : K → Bool → Prop) :
    Expr I K → Bool → List I → List (K × Expr I K) → Prop
  | leaf (i) : Proof x k permit (.raw i) (x i) [i] []
  | neg {g b L V} : Proof x k permit g b L V →
      Proof x k permit (.inv g) (!b) L V
  | left {b l r L V} : Proof x k permit l b L V →
      Proof x k permit (.join b l r) b L V
  | right {b l r L V} : Proof x k permit r b L V →
      Proof x k permit (.join b l r) b L V
  | both {b l r L V L' V'} :
      Proof x k permit l (!b) L V → Proof x k permit r (!b) L' V' →
      Proof x k permit (.join b l r) (!b) (L ++ L') (V ++ V')
  | stop {g} (e) : permit e true →
      Proof x k permit (.pin e g) (k e) [] [(e,g)]
  | keep {g b L V} (e) : permit e false → Proof x k permit g b L V →
      Proof x k permit (.pin e g) b L ((e,g) :: V)

def exactPins (m : K → Bool) (e : K) (a : Bool) := m e = a

theorem witness (t : Expr I K) (x : I → Bool) (m k : K → Bool) :
    ∃ L V, Proof x k (exactPins m) t (val x m k t) L V := by
  induction t with
  | raw i => exact ⟨_,_,.leaf i⟩
  | pin e g ih =>
    obtain ⟨l,v,p⟩ := ih
    cases h : m e
    · rw [val,h]
      exact ⟨_,_,.keep e h p⟩
    · rw [val,h]
      exact ⟨_,_,.stop e h⟩
  | inv g ih =>
    obtain ⟨l,v,p⟩ := ih
    exact ⟨_,_,.neg p⟩
  | join b l r ih jh =>
    obtain ⟨_,_,p⟩ := ih
    obtain ⟨_,_,q⟩ := jh
    rw [val]
    by_cases hl : val x m k l = b
    · rw [if_pos hl]
      rw [hl] at p
      exact ⟨_,_,.left p⟩
    rw [if_neg hl]
    by_cases hr : val x m k r = b
    · rw [hr] at q ⊢
      exact ⟨_,_,.right q⟩
    have neq (a : Bool) (h : a ≠ b) : a = (!b) := by
      cases a <;> cases b <;> simp_all
    rw [neq _ hl] at p
    rw [neq _ hr] at q ⊢
    exact ⟨_,_,.both p q⟩

theorem loosen (p : Proof x k permit t b L V) :
    Proof x k (fun _ _ => True) t b L V := by
  induction p with
  | leaf i => exact .leaf i
  | neg _ ih => exact .neg ih
  | left _ ih => exact .left ih
  | right _ ih => exact .right ih
  | both _ _ ih jh => exact .both ih jh
  | stop e _ => exact .stop e trivial
  | keep e _ _ ih => exact .keep e trivial ih

/-- A replay may change the raw inputs or the mask. A visited decision can
    change harmlessly if the source gives the forced bit on both sides. -/
theorem replay (p : Proof x k (exactPins m) t b L V)
    (y : I → Bool) (n : K → Bool)
    (hx : ∀ i ∈ L, y i = x i)
    (hm : ∀ e g, (e,g) ∈ V → m e = n e ∨
      (val x m k g = k e ∧ val y n k g = k e)) :
    val y n k t = b := by
  induction p generalizing y n with
  | leaf i => exact hx i (by simp)
  | neg _ ih => rw [val,ih y n hx hm]
  | left _ ih => simp [val,ih y n hx hm]
  | right _ ih => simp [val,ih y n hx hm]
  | both _ _ ih jh =>
    have a := ih y n (fun i h => hx i (List.mem_append_left _ h))
      (fun e g h => hm e g (List.mem_append_left _ h))
    have d := jh y n (fun i h => hx i (List.mem_append_right _ h))
      (fun e g h => hm e g (List.mem_append_right _ h))
    simp [val,a,d]
  | @stop g e use =>
    rw [val]
    rcases hm e g (by simp) with same | ⟨_,agree⟩
    · simp [← same,show m e = true from use]
    · simp [agree]
  | @keep g b L V e use _ ih =>
    have old := ih x m (fun _ _ => rfl) (fun _ _ _ => .inl rfl)
    have new := ih y n hx (fun i j h => hm i j (by simp [h]))
    rw [val]
    rcases hm e g (by simp) with same | ⟨agree,_⟩
    · simp [← same,show m e = false from use,new]
    · rw [← agree,old,new]
      simp

def Slice (H : I → Prop) (x : I → Bool) := ∀ i, H i → x i = true

def Supported (H : I → Prop) (k m : K → Bool) (t : Expr I K) :=
  ∀ x, val x m k t = true → Slice H x

def Edge (H : I → Prop) (k : K → Bool) (t : Expr I K) (x : I → Bool) (e : K) :=
  ∃ L V g, Proof x k (fun _ _ => True) t true L V ∧
    (e,g) ∈ V ∧ (∀ i, H i → i ∈ L) ∧
    ∃ L' V' b, Proof x k (fun _ _ => True) g b L' V' ∧ b ≠ k e

variable [DecidableEq I] {H : I → Prop}

theorem positiveLeaves (ok : Supported H k m t)
    (p : Proof x k (exactPins m) t true L V) :
    ∀ i, H i → i ∈ L := by
  intro i hi
  apply Classical.byContradiction
  intro missing
  let y (j : I) := if j = i then false else x j
  have stays : val y m k t = true := by
    apply replay p
    · intro j hj
      have diff : j ≠ i := by rintro rfl; contradiction
      simp [y,diff]
    · exact fun _ _ _ => .inl rfl
  have bad := ok y stays i hi
  simp [y] at bad

theorem change (ok : Supported H k m t)
    (yes : val x m k t = true) (no : val x n k t = false) :
    ∃ e, m e ≠ n e ∧ Edge H k t x e := by
  obtain ⟨L,V,p⟩ := witness t x m k
  rw [yes] at p
  have hits := positiveLeaves ok p
  apply Classical.byContradiction
  intro missing
  have preserves : val x n k t = true := by
    apply replay p x n (fun _ _ => rfl)
    intro e g mem
    by_cases same : m e = n e
    · exact Or.inl same
    have fixed (o : K → Bool) : val x o k g = k e := by
      apply Classical.byContradiction
      intro ne
      obtain ⟨L',V',q⟩ := witness g x o k
      exact missing ⟨e,same,L,V,g,loosen p,mem,hits,L',V',_,loosen q,ne⟩
    exact .inr ⟨fixed m,fixed n⟩
  simp [no] at preserves

theorem decode (s : Supported H k m t) (u : Supported H k n t)
    (rows : (I → Bool) → Prop) (pins : K → Prop)
    (cover : ∀ y e, Slice H y → Edge H k t y e → rows y ∨ pins e)
    (recorded : ∀ y, rows y → val y m k t = val y n k t)
    (decisions : ∀ e, pins e → m e = n e) :
    ∀ y, val y m k t = val y n k t := by
  intro y
  have agree {e} (onRow : Slice H y) (edge : Edge H k t y e) :
      val y m k t = val y n k t ∨ m e = n e :=
    (cover y e onRow edge).imp (recorded y) (decisions e)
  cases a : val y m k t <;> cases d : val y n k t
  · rfl
  · obtain ⟨e,diff,edge⟩ := change u d a
    rcases agree (u y d) edge with eq | eq
    · simp [a,d] at eq
    · exact (diff eq.symm).elim
  · obtain ⟨e,diff,edge⟩ := change s a d
    rcases agree (s y a) edge with eq | eq
    · simp [a,d] at eq
    · exact (diff eq).elim
  · rfl

#print axioms TerminalCover.witness
#print axioms TerminalCover.replay
#print axioms TerminalCover.positiveLeaves
#print axioms TerminalCover.change
#print axioms TerminalCover.decode
end TerminalCover
