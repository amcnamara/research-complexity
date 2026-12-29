import Mathlib.Tactic

/-! X indexes the surviving points of a single filtered branch. Each wire at
an address carries just one bit, so the three AND inputs can, in principle,
have different witnesses. The intermediate injectivity condition is local. -/
namespace WidthReview
variable {q : ℕ} {X F : Type*}
abbrev Address (q : ℕ) := Fin q → Bool
abbrev Table (q : ℕ) (F : Type*) := Address q → F → Prop

def deposit (loc : X → Address q) (data : X → F → Prop) : Table q F :=
  fun a t => ∃ x, loc x = a ∧ data x t

def move (p : F) (sign : Bool → F) (i : Fin q) (tab : Table q F) : Table q F :=
  fun dest t => ∃ src b, Function.update src i b = dest ∧
    tab src p ∧ tab src (sign b) ∧ tab src t

theorem oneMove (p : F) (sign : Bool → F) (i : Fin q)
    (loc : X → Address q) (data : X → F → Prop) (nextBit : X → Bool)
    (present : ∀ x, data x p)
    (flag : ∀ x b, data x (sign b) ↔ nextBit x = b)
    (unique : Function.Injective loc) :
    move p sign i (deposit loc data) =
    deposit (fun x => Function.update (loc x) i (nextBit x)) data := by
  funext dest t
  apply propext
  constructor
  · rintro ⟨src,b,eq,_,⟨x,hx,fx⟩,⟨y,hy,fy⟩⟩
    have same := unique (hx.trans hy.symm)
    subst y
    exact ⟨x, by dsimp only; rw [hx, (flag x b).mp fx, eq], fy⟩
  · rintro ⟨x,hx,fx⟩
    exact ⟨loc x, nextBit x, hx, ⟨x,rfl,present x⟩,
      ⟨x,rfl,(flag x _).mpr rfl⟩, ⟨x,rfl,fx⟩⟩

def mixed (old new : X → Address q) (h : ℕ) (x : X) : Address q :=
  fun i => if i.val < h then new x i else old x i

def circuit (p : F) (key : Fin q → Bool → F) (t : Table q F) : ℕ → Table q F
  | 0 => t
  | h+1 => if ok : h < q then
      move p (key ⟨h,ok⟩) ⟨h,ok⟩ (circuit p key t h)
    else circuit p key t h

theorem route (p : F) (key : Fin q → Bool → F) (old new : X → Address q)
    (data : X → F → Prop) (present : ∀ x, data x p)
    (flag : ∀ x i b, data x (key i b) ↔ new x i = b)
    (sep : ∀ h < q, Function.Injective (mixed old new h)) :
    circuit p key (deposit old data) q = deposit new data := by
  have inv (h : ℕ) (le : h ≤ q) :
      circuit p key (deposit old data) h = deposit (mixed old new h) data := by
    induction h with
    | zero =>
      have first : mixed old new 0 = old := by
        funext x i
        simp [mixed]
      rw [circuit, first]
    | succ h ih =>
      have lt : h < q := le
      let i : Fin q := ⟨h,lt⟩
      have step : (fun x => Function.update (mixed old new h x) i (new x i)) =
          mixed old new (h+1) := by
        funext x j
        by_cases eq : j = i
        · subst j
          simp [mixed,i]
        · have ne : j.val ≠ h := fun he => eq (Fin.ext he)
          have iff : j.val < h+1 ↔ j.val < h := by omega
          rw [Function.update_of_ne eq]
          simp only [mixed, iff]
      rw [circuit, dif_pos lt, ih (by omega),
        oneMove p (key i) i _ data (fun x => new x i) present
          (fun x b => flag x i b) (sep h lt), step]
  have last : mixed old new q = new := by
    funext x i
    exact if_pos i.isLt
  rw [inv q le_rfl, last]

#print axioms oneMove
#print axioms route
end WidthReview
