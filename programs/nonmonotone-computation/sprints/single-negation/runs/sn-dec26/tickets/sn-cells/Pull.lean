import Std

/- Pulling an increasing switch through the two representations. The
   cost predicate abstracts positive DAGs. The only gate closure needed
   for folding cases is one AND followed by one OR. -/
namespace CellPull

abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
variable {I J K : Type}

def le (x y : Word I) := ∀ i, x i → y i
def increasing (h : Bit I) := ∀ x y, le x y → h x → h y
def between (lo hi z : Bit I) (x : Word I) := (lo x → z x) ∧ (z x → hi x)
def face (vars : List I) (a x : Word I) := ∀ i ∈ vars, x i ↔ a i
def merge (i : I) (z w : Bit I) (x : Word I) := z (fun j => j ≠ i ∧ x j) ∨ (x i ∧ w x)

variable (lo hi : Bit I) (Cost : Bit I → Nat → Prop)

/-- A circuit only needs to give the two inequalities on the specified face.
    The function it computes on other words plays no role. -/
def faces (vars : List I) (u : Nat) :=
  ∀ a, ∃ z, Cost z u ∧ ∀ x, face vars a x → between lo hi z x

theorem fold (pos : increasing hi)
    (gate : ∀ i z w u, Cost z u → Cost w u → Cost (merge i z w) (2*u+2))
    (vars : List I) (u : Nat) (parts : faces lo hi Cost vars u) :
    ∃ z c, Cost z c ∧ c+2 = 2^vars.length*(u+2) ∧ ∀ x, between lo hi z x := by
  induction vars generalizing u with
  | nil =>
    obtain ⟨z,price,h⟩ := parts (fun _ => False)
    exact ⟨z,u,price,by simp,fun x => h x (by simp [face])⟩
  | cons i t ih =>
    have reduced : faces lo hi Cost t (2*u+2) := by
      intro a
      obtain ⟨z,pz,hz⟩ := parts (fun j => j ≠ i ∧ a j)
      obtain ⟨w,pw,hw⟩ := parts (fun j => j = i ∨ a j)
      refine ⟨merge i z w,gate i _ _ _ pz pw,?_⟩
      intro x rest
      have lower : face (i::t) (fun j => j ≠ i ∧ a j) (fun j => j ≠ i ∧ x j) := by
        intro j mem
        rcases List.mem_cons.mp mem with e | inTail
        · subst j; simp
        exact and_congr_right (fun _ => rest j inTail)
      have upper (on : x i) : face (i::t) (fun j => j = i ∨ a j) x := by
        intro j mem
        by_cases e : j = i
        · subst j; simp [on]
        simpa only [e,false_or] using
          (show x j ↔ a j from rest j ((List.mem_cons.mp mem).resolve_left e))
      constructor
      · intro yes
        by_cases on : x i
        · exact Or.inr ⟨on,(hw x (upper on)).1 yes⟩
        apply Or.inl
        apply (hz _ lower).1
        have e : (fun j => j ≠ i ∧ x j) = x := by
          funext j
          by_cases h : j = i
          · subst j; simp [on]
          simp [h]
        rw [e]
        exact yes
      rintro (hit | ⟨on,hit⟩)
      · exact pos _ x (fun _ h => h.2) ((hz _ lower).2 hit)
      exact (hw x (upper on)).2 hit
    obtain ⟨z,c,price,count,h⟩ := ih _ reduced
    refine ⟨z,c,price,?_,h⟩
    rw [count,List.length_cons,Nat.pow_succ,Nat.mul_assoc]
    congr 1

/-- Score bounds on two (possibly unordered) positive fillings suffice
    to provide all the faces needed by fold. -/
theorem freeze (left right : Word I → Word J) (h z o : Bit J) (pos : increasing h)
    (score : Word J → Int) (t : Int)
    (zero : ∀ y, score y < t → (h y ↔ z y))
    (one : ∀ y, t ≤ score y → (h y ↔ o y))
    (vars : List I) (u : Nat)
    (trials : ∀ a, ∃ p q : Word I → Word J, ∃ m : Int,
      Cost (fun x => z (p x)) u ∧ Cost (fun x => o (q x)) u ∧
      ∀ x, face vars a x →
        le (left x) (p x) ∧ le (p x) (right x) ∧
        le (left x) (q x) ∧ le (q x) (right x) ∧
        score (p x) ≤ m ∧ m ≤ score (q x)) :
    faces (fun x => h (left x)) (fun x => h (right x)) Cost vars u := by
  intro a
  obtain ⟨p,q,m,pc,qc,bounds⟩ := trials a
  by_cases off : m < t
  · refine ⟨fun x => z (p x),pc,?_⟩
    intro x hx
    obtain ⟨l,r,_,_,v,_⟩ := bounds x hx
    have e := zero (p x) (by omega)
    exact ⟨fun yes => e.mp (pos _ _ l yes),fun yes => pos _ _ r (e.mpr yes)⟩
  refine ⟨fun x => o (q x),qc,?_⟩
  intro x hx
  obtain ⟨_,_,l,r,_,v⟩ := bounds x hx
  have e := one (q x) (by omega)
  exact ⟨fun yes => e.mp (pos _ _ l yes),fun yes => pos _ _ r (e.mpr yes)⟩

theorem outer (left right : Word I → Word J)
    (f : Bit I) (h : K → Bit J) (z : K → Bit I)
    (c : Word J → Word K → Prop)
    (pos : ∀ x y u v, le x y → le u v → c x u → c y v)
    (ord : ∀ x, le (left x) (right x))
    (low : ∀ x, c (left x) (fun j => h j (left x)) ↔ f x)
    (high : ∀ x, c (right x) (fun j => h j (right x)) ↔ f x)
    (signals : ∀ j x, between (fun a => h j (left a)) (fun a => h j (right a)) (z j) x)
    (x : Word I) : c (left x) (fun j => z j x) ↔ f x := by
  constructor
  · intro yes
    exact (high x).mp (pos _ _ _ _ (ord x) (fun j => (signals j x).2) yes)
  intro yes
  exact pos _ _ _ _ (fun _ a => a) (fun j => (signals j x).1) ((low x).mpr yes)

/-- Bounds for one signed coefficient in (7), with lo and hi the
    lower and upper map values at the input. -/
def term (w : Int) (p : Bool) := if p then w else 0

theorem signed (w : Int) (row col lo hi : Bool)
    (low : lo = true → row = true) (high : col = false → hi = true) :
    let u := if 0 ≤ w then term w row else term w (!col)
    let l := if 0 ≤ w then term w (!col) else term w row
    term w (if 0 ≤ w then lo else hi) ≤ u ∧
    l ≤ term w (if 0 ≤ w then hi else lo) ∧
    u - l = term w.natAbs row + term w.natAbs col - (w.natAbs : Int) := by
  by_cases sign : 0 ≤ w <;> cases row <;> cases col <;> cases lo <;> cases hi <;>
    simp [sign,term] at low high ⊢ <;> omega

#print axioms signed
#print axioms freeze
#print axioms fold
#print axioms outer
end CellPull
