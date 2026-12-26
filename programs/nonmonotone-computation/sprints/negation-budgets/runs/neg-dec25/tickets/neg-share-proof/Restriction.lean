import Std

/-!
Semantic DAGs with signed literals and constants as leaves. The list of earlier wires is
retained after every operation. All gate outputs must be cubes on the SAME remaining block.
The last implication takes the terminal five-vertex obstruction as a hypothesis.
-/
namespace TournamentRestriction

structure Board where
  beats : Nat → Nat → Prop
  asymm : ∀ i j, beats i j → ¬ beats j i
  total : ∀ i j, i ≠ j → ¬ beats i j → beats j i

abbrev Wire := Board → Prop

structure Block where
  live : List Nat
  ok : Board → Prop
  vary : ∀ {x y : Board} {i j}, ok x → ok y →
    x.beats i j → ¬ y.beats i j → i ∈ live ∧ j ∈ live

def start (n : Nat) : Block where
  live := List.range n
  ok x := ∀ i j, n ≤ i ∨ n ≤ j → (x.beats i j ↔ i < j)
  vary := by
    intro x y i j hx hy hxy hne
    have inside : ¬(n ≤ i ∨ n ≤ j) :=
      fun h => hne ((hy i j h).mpr ((hx i j h).mp hxy))
    simp only [List.mem_range]
    omega

def bottom (A : Block) (v : Nat) : Block where
  live := A.live.erase v
  ok x := A.ok x ∧ ∀ b ∈ A.live, ¬x.beats v b
  vary := by
    intro x y i j hx hy yes no
    obtain ⟨hi,hj⟩ := A.vary hx.1 hy.1 yes no
    have ij : i ≠ j := by
      intro h
      subst j
      exact x.asymm i i yes yes
    have iv : i ≠ v := fun h => hx.2 j hj (h ▸ yes)
    have jv : j ≠ v := fun h => hy.2 i hi (h ▸ y.total i j ij no)
    exact ⟨(List.mem_erase_of_ne iv).mpr hi, (List.mem_erase_of_ne jv).mpr hj⟩

inductive From (A : Block) : Block → Prop where
  | refl : From A A
  | more {B v} : From A B → v ∈ B.live → From A (bottom B v)

/-- Semantic subcube. An assignment satisfying every forced literal is accepted. -/
def Cube (A : Block) (f : Wire) : Prop :=
  ∀ x, A.ok x → (∀ i j, (∀ y, A.ok y → f y → y.beats i j) → x.beats i j) → f x

theorem Cube.const {A : Block} {f : Wire} {v : Prop}
    (h : ∀ x, A.ok x → (f x ↔ v)) : Cube A f := by
  intro x hx all
  apply (h x hx).mpr
  apply Classical.byContradiction
  intro nv
  have loop := all 0 0 (fun y hy fy => (nv ((h y hy).mp fy)).elim)
  exact x.asymm _ _ loop loop

theorem Cube.lit (A : Block) (i j : Nat) : Cube A (fun x => x.beats i j) :=
  fun _ _ all => all i j (fun _ _ r => r)

theorem Cube.meet {A : Block} {f g : Wire} (hf : Cube A f) (hg : Cube A g) :
    Cube A (fun x => f x ∧ g x) := by
  intro x hx all
  exact ⟨hf x hx (fun i j h => all i j (fun y hy fg => h y hy fg.1)),
         hg x hx (fun i j h => all i j (fun y hy fg => h y hy fg.2))⟩

theorem Cube.change {A : Block} {f g : Wire} (hf : Cube A f)
    (heq : ∀ x, A.ok x → (g x ↔ f x)) : Cube A g :=
  fun x hx all => (heq x hx).mpr (hf x hx (fun i j h =>
    all i j (fun y hy gy => h y hy ((heq y hy).mp gy))))

theorem Cube.shrink {A B : Block} {f : Wire} (hf : Cube A f)
    (le : ∀ x, B.ok x → A.ok x) : Cube B f :=
  fun x hx all => hf x (le x hx)
    (fun i j h => all i j (fun y hy fy => h y (le y hy) fy))

inductive Step (A : Block) : Block → Prop where
  | keep : Step A A
  | drop {v} : v ∈ A.live → Step A (bottom A v)

theorem Step.smaller {A B : Block} (h : Step A B) : ∀ x, B.ok x → A.ok x := by
  cases h with
  | keep => exact fun _ hx => hx
  | drop _ => exact fun _ hx => hx.1

theorem Step.count {A B : Block} (h : Step A B) :
    A.live.length ≤ B.live.length + 1 := by
  cases h with
  | keep => omega
  | drop hv => simp only [bottom, List.length_erase_of_mem hv]; omega

theorem Step.append {A B C : Block} (s : Step B C) (h : From A B) : From A C := by
  cases s with
  | keep => exact h
  | drop hv => exact .more h hv

/-- A mixed cube must have a comparison common to every positive instance
and absent on some negative instance. Put its winning endpoint last. -/
theorem kill {A : Block} {f : Wire} (hf : Cube A f) :
    ∃ B, Step A B ∧ ∃ v : Prop, ∀ x, B.ok x → (f x ↔ v) := by
  by_cases one : ∀ x, A.ok x → f x
  · exact ⟨A,.keep,True,fun x hx => iff_true_intro (one x hx)⟩
  by_cases zero : ∀ x, A.ok x → ¬ f x
  · exact ⟨A,.keep,False,fun x hx => iff_false_intro (zero x hx)⟩
  have sep : ∃ i j, (∀ y, A.ok y → f y → y.beats i j) ∧
      (∃ x, A.ok x ∧ ¬x.beats i j) := by
    apply Classical.byContradiction
    intro no
    exact one (fun x hx => hf x hx (fun i j hij =>
      Classical.byContradiction (fun bad => no ⟨i,j,hij,x,hx,bad⟩)))
  obtain ⟨i,j,hij,x,hx,bad⟩ := sep
  have both : i ∈ A.live ∧ j ∈ A.live := by
    apply Classical.byContradiction
    intro no
    exact zero (fun y hy fy => no (A.vary hy hx (hij y hy fy) bad))
  exact ⟨bottom A i,.drop both.1,False,fun y hy =>
    iff_false_intro (fun fy => hy.2 j both.2 (hij y hy.1 fy))⟩

/-- Reuse and arbitrary fan-out are expressed by list membership. A paid OR
or internal negation adds one to r. Orientations in either direction are leaves. -/
inductive DAG : List Wire → Nat → Prop where
  | nil : DAG [] 0
  | lit {l r} (i j : Nat) : DAG l r → DAG ((fun x => x.beats i j) :: l) r
  | const {l r} (v : Prop) : DAG l r → DAG ((fun _ => v) :: l) r
  | meet {l r f g} : DAG l r → f ∈ l → g ∈ l → DAG ((fun x => f x ∧ g x) :: l) r
  | inv {l r f} : DAG l r → f ∈ l → DAG ((fun x => ¬f x) :: l) (r+1)
  | join {l r f g} : DAG l r → f ∈ l → g ∈ l → DAG ((fun x => f x ∨ g x) :: l) (r+1)

def Common (B : Block) (l : List Wire) := ∀ f ∈ l, Cube B f

theorem Common.cons {B : Block} {l : List Wire} {f : Wire} (h : Common B l)
    (c : Cube B f) : Common B (f :: l) := by
  intro g hg
  rcases List.mem_cons.mp hg with hgf|hg
  · exact hgf.symm ▸ c
  · exact h g hg

theorem Common.step {B C : Block} {l : List Wire} (h : Common B l)
    (s : Step B C) : Common C l := fun g hg => (h g hg).shrink s.smaller

theorem restrict (A : Block) {l : List Wire} {r : Nat} (d : DAG l r) :
    ∃ B, From A B ∧ A.live.length ≤ B.live.length + r ∧ Common B l := by
  induction d with
  | nil => exact ⟨A,.refl,by omega,fun _ h => (List.not_mem_nil h).elim⟩
  | lit i j _ ih =>
    obtain ⟨B,p,c,h⟩ := ih
    exact ⟨B,p,c,h.cons (.lit B i j)⟩
  | const v _ ih =>
    obtain ⟨B,p,c,h⟩ := ih
    exact ⟨B,p,c,h.cons (.const (v := v) (fun _ _ => Iff.rfl))⟩
  | meet _ hf hg ih =>
    obtain ⟨B,p,c,h⟩ := ih
    exact ⟨B,p,c,h.cons ((h _ hf).meet (h _ hg))⟩
  | inv _ hf ih =>
    obtain ⟨B,p,c,h⟩ := ih
    obtain ⟨C,s,v,e⟩ := kill (h _ hf)
    have := s.count
    exact ⟨C,s.append p,by omega,
      (h.step s).cons (.const (v := ¬v) (fun x hx => not_congr (e x hx)))⟩
  | @join l r f g _ hf hg ih =>
    obtain ⟨B,p,c,h⟩ := ih
    obtain ⟨C,s,v,e⟩ := kill (h _ hf)
    have := s.count
    refine ⟨C,s.append p,by omega,(h.step s).cons ?_⟩
    by_cases hv : v
    · exact .const (v := True) (fun x hx => iff_true_intro (.inl ((e x hx).mpr hv)))
    · refine Cube.change ((h.step s) g hg) ?_
      intro x hx
      exact or_iff_right (fun fx => hv ((e x hx).mp fx))

theorem price {n r : Nat} {l outputs : List Wire} (d : DAG l r) (use : outputs ⊆ l)
    (terminal : ∀ B, From (start n) B → Common B outputs → B.live.length ≤ 4) :
    n ≤ r + 4 := by
  obtain ⟨B,p,c,h⟩ := restrict (start n) d
  have := terminal B p (fun f hf => h f (use hf))
  simp only [start, List.length_range] at c
  omega

def Fixed (B : Block) (l : List Wire) :=
  ∀ f ∈ l, ∃ v : Prop, ∀ x, B.ok x → (f x ↔ v)

theorem freeze {A B : Block} {outputs : List Wire} (p : From A B)
    (h : Common B outputs) :
    ∃ C, From A C ∧ B.live.length ≤ C.live.length + outputs.length ∧
      Fixed C outputs ∧ (∀ x, C.ok x → B.ok x) := by
  induction outputs generalizing B with
  | nil => exact ⟨B,p,by simp,fun _ hh => (List.not_mem_nil hh).elim,fun _ o => o⟩
  | cons f l ih =>
    obtain ⟨D,s,v,e⟩ := kill (h f (by simp))
    have h' : Common D l := fun g hg => (h g (List.mem_cons_of_mem _ hg)).shrink s.smaller
    obtain ⟨C,q,c,fixed,sub⟩ := ih (s.append p) h'
    have := s.count
    refine ⟨C,q,by simp only [List.length_cons]; omega,?_,fun x hx => s.smaller x (sub x hx)⟩
    intro g hg
    rcases List.mem_cons.mp hg with eq|mem
    · subst g
      exact ⟨v,fun x hx => e x (sub x hx)⟩
    · exact fixed g mem

theorem binary {n r : Nat} {l outputs : List Wire} (d : DAG l r) (use : outputs ⊆ l)
    (terminal : ∀ B, From (start n) B → Fixed B outputs → B.live.length ≤ 1) :
    n ≤ r + outputs.length + 1 := by
  obtain ⟨B,p,c,h⟩ := restrict (start n) d
  have h' : Common B outputs := fun f hf => h f (use hf)
  obtain ⟨C,q,e,fixed,_⟩ := freeze p h'
  have := terminal C q fixed
  simp only [start, List.length_range] at c
  omega

/-- Common denominator 1024 at five labels. -/
theorem noFive (stars triangles : Nat) (total : stars + triangles = 1024)
    (s : stars ≤ 5 * 64) (t : triangles ≤ 20 * 32) : False := by omega

#print axioms kill
#print axioms restrict
#print axioms price
#print axioms binary
#print axioms noFive

end TournamentRestriction
