import Std.Tactic

/- The single-coloring test in (18), with actual parity on each list.
   All existential choices below specify semantics. The two positive
   rails computing each attainable parity are costed in price.md. -/
namespace Completion
open Classical
variable {I C : Type}

abbrev W (I : Type) := I → Bool → Prop
def sub (x y : W I) := ∀ i b, x i b → y i b
def mono (g : W I → Prop) := ∀ ⦃x y⦄, sub x y → g x → g y
def free (x : W I) := ∀ i b, x i b → ¬ x i (!b)
def hole (x : W I) (i : I) := ¬ ∃ b, x i b
def neg (x : W I) : W I := fun i b => ¬ x i b
def rails (u : W I) (skip : I → Prop) : W I := fun i b => skip i ∨ u i (!b)

structure Coloring (I C : Type) where
  color : I → C
  group : C → List I
  mem : ∀ c i, i ∈ group c ↔ color i = c
  once : ∀ c, (group c).Nodup

def parity (w : I → Bool) : List I → Bool
  | [] => false
  | i :: l => Bool.xor (w i) (parity w l)

theorem same {u v : I → Bool} (l : List I)
    (h : ∀ j, j ∈ l → u j = v j) : parity u l = parity v l := by
  induction l with
  | nil => rfl
  | cons i l ih =>
    rw [parity, parity, h i (by simp), ih (fun j p => h j (by simp [p]))]

private theorem leftX {a b : Bool} (ne : a ≠ b) (c : Bool) :
    Bool.xor a c ≠ Bool.xor b c := by
  cases a <;> cases b <;> cases c <;> simp_all

private theorem rightX {a b : Bool} (ne : a ≠ b) (c : Bool) :
    Bool.xor c a ≠ Bool.xor c b := by
  cases a <;> cases b <;> cases c <;> simp_all

theorem change {u v : I → Bool} (l : List I) (nodup : l.Nodup)
    (i : I) (mem : i ∈ l) (ne : u i ≠ v i)
    (h : ∀ j, j ∈ l → j ≠ i → u j = v j) : parity u l ≠ parity v l := by
  induction l with
  | nil => simp at mem
  | cons j l ih =>
    obtain ⟨nj,tail⟩ := List.nodup_cons.mp nodup
    rw [parity, parity]
    by_cases eq : j = i
    · subst j
      have agree := same (u := u) (v := v) l (fun k p => h k (by simp [p])
        (fun e => nj (e ▸ p)))
      rw [agree]
      exact leftX ne _
    · have m : i ∈ l := (List.mem_cons.mp mem).resolve_left (Ne.symm eq)
      rw [h j (by simp) eq]
      exact rightX (ih tail m (fun k p => h k (by simp [p]))) _

-- A proof-only orientation choosing a present port wherever possible.
noncomputable def pick (x : W I) (i : I) := if x i false then false else true

theorem picked {x : W I} {i : I} (p : ∃ b, x i b) : x i (pick x i) := by
  unfold pick
  split
  · assumption
  · obtain ⟨b,h⟩ := p
    cases b <;> simp_all

private theorem unique {x : W I} (fx : free x) (i : I) {a b : Bool}
    (pa : x i a) (pb : x i b) : a = b := by
  cases a <;> cases b <;> first | rfl | exact False.elim (fx i _ pa pb)

variable (f : Coloring I C)
def good (x : W I) :=
  ∀ i j, i ≠ j → f.color i = f.color j → (∃ b, x i b) ∨ (∃ b, x j b)

def expand (x : W I) (skip : I → Prop) (sig : C → Bool) : W I :=
  fun i b => x i b ∨ (¬ skip i ∧ ∃ d : I → Bool, d i = b ∧
    parity d (f.group (f.color i)) = sig (f.color i) ∧
    ∀ j, j ∈ f.group (f.color i) → j ≠ i → x j (d j))

theorem fill (x : W I) (hx : good f x) (skip : I → Prop) (sig : C → Bool)
    (i : I) (ns : ¬ skip i) : ∃ b, expand f x skip sig i b := by
  by_cases has : ∃ b, x i b
  · exact ⟨_,Or.inl (picked has)⟩
  let p := pick x
  let l := f.group (f.color i)
  have rest : ∀ j, j ∈ l → j ≠ i → x j (p j) := by
    intro j hj ji
    exact picked ((hx j i ji ((f.mem _ j).mp hj)).resolve_right has)
  by_cases ok : parity p l = sig (f.color i)
  · exact ⟨p i,Or.inr ⟨ns,p,rfl,ok,rest⟩⟩
  let q : I → Bool := fun j => if j = i then !(p j) else p j
  have flips : q i ≠ p i := by simp [q]
  have agree : ∀ j, j ∈ l → j ≠ i → q j = p j :=
    fun j _ ji => by simp [q,ji]
  have flipsSum := change l (f.once _) i ((f.mem _ _).mpr rfl) flips agree
  have eq : parity q l = sig (f.color i) := by
    cases a : parity q l <;> cases b : parity p l <;>
      cases c : sig (f.color i) <;> simp_all
  exact ⟨q i,Or.inr ⟨ns,q,rfl,eq,fun j hj ji =>
    (agree j hj ji).symm ▸ rest j hj ji⟩⟩

noncomputable def sign (x : W I) (c : C) := parity (pick x) (f.group c)

theorem fixed (x : W I) (fx : free x) :
    expand f x (hole x) (sign f x) = x := by
  funext i b
  apply propext
  refine ⟨?_,Or.inl⟩
  rintro (yes|⟨ns,d,bit,eq,rest⟩)
  · exact yes
  have has : ∃ a, x i a := Classical.byContradiction ns
  have hit : d i = pick x i := by
    apply Classical.byContradiction
    intro bad
    apply change _ (f.once (f.color i)) i ((f.mem _ _).mpr rfl) bad _ eq
    exact fun j hj ji => unique fx j (rest j hj ji)
      (picked ⟨d j,rest j hj ji⟩)
  rw [← bit,hit]
  exact picked has

structure Source (I : Type) where
  a : W I → Prop
  g : W I → Prop
  target : W I → Prop
  mg : mono g
  mt : mono target
  high : ∀ x, g x → (a x ↔ target x)

variable (s : Source I) (small : (I → Prop) → Prop)

def test (x : W I) :=
  good f x ∧ ∀ skip, small skip → ∀ sig,
    let u := expand f x skip sig
    s.a u ∨ ¬ s.g (neg (rails u skip))

theorem complete (x : W I) (fx : s.target x) (hx : good f x) :
    test f s small x := by
  refine ⟨hx,?_⟩
  intro skip _ sig
  let u := expand f x skip sig
  have xu : sub x u := fun _ _ h => Or.inl h
  by_cases gu : s.g u
  · exact Or.inl ((s.high u gu).mpr (s.mt xu fx))
  right
  intro bad
  apply gu
  refine s.mg ?_ bad
  intro i b off
  obtain ⟨a,pa⟩ := fill f x hx skip sig i (fun si => off (Or.inl si))
  have no : ¬ u i (!b) := fun p => off (Or.inr p)
  have ha : u i a := pa
  cases a <;> cases b <;> first | exact ha | exact False.elim (no ha)

theorem sound (y : W I) (fy : ¬ s.target y) (gy : s.g y)
    (ny : free y) (few : small (hole y)) : ¬ test f s small y := by
  intro accepted
  have gate := accepted.2 (hole y) few (sign f y)
  dsimp only at gate
  rw [fixed f y ny] at gate
  rcases gate with a|ng
  · exact fy ((s.high y gy).mp a)
  apply ng
  refine s.mg ?_ gy
  intro i b on off
  exact off.elim (fun absent => absent ⟨b,on⟩) (ny i b on)

#print axioms change
#print axioms fill
#print axioms fixed
#print axioms complete
#print axioms sound
end Completion
