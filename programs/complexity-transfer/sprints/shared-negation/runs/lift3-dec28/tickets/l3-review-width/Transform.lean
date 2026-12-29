import Mathlib.Tactic

/-! Address a word by a shorter word and a last bit. Every choice of
slice, query and parity is a wiring constant. The declarations describe
the two binary recursions, including their zero-dimensional boundaries. -/
namespace WidthReview
def Word : ℕ → Type
  | 0 => Unit
  | n+1 => Word n × Bool

def plus (x y : Bool) : Bool := if x then !y else y

def dot : (n : ℕ) → Word n → Word n → Bool
  | 0 => fun _ _ => false
  | n+1 => fun u x => plus (dot n u.1 x.1) (u.2 && x.2)

def forward : (n : ℕ) → (Word n → Prop) → Word n → Bool → Prop
  | 0 => fun S _ b => S () ∧ b = false
  | n+1 => fun S =>
    let lo := forward n (fun x => S (x,false))
    let hi := forward n (fun x => S (x,true))
    fun u b => lo u.1 b ∨ hi u.1 (plus b u.2)

def backward : (n : ℕ) → (Word n → Bool → Prop) → Word n → Prop
  | 0 => fun D _ => D () false
  | n+1 => fun D =>
    let child := fun a => backward n (fun u b => D (u,false) b ∧ D (u,true) (plus b a))
    fun x => child x.2 x.1

private theorem flip (x y z : Bool) : plus x y = z ↔ x = plus z y := by
  cases x <;> cases y <;> cases z <;> decide

private theorem zeroBit (x : Bool) : plus x false = x := by
  cases x <;> decide

theorem anyForm (n : ℕ) (S : Word n → Prop) (u : Word n) (b : Bool) :
    forward n S u b ↔ ∃ x, S x ∧ dot n u x = b := by
  induction n generalizing b with
  | zero =>
    change (S () ∧ b = false) ↔ ∃ x : Unit, S x ∧ false = b
    constructor
    · rintro ⟨hs,hb⟩
      exact ⟨(),hs,hb.symm⟩
    · rintro ⟨⟨⟩,hs,hb⟩
      exact ⟨hs,hb.symm⟩
  | succ n ih =>
    rw [forward]
    dsimp only
    rw [ih, ih]
    constructor
    · rintro (⟨x,h,e⟩ | ⟨x,h,e⟩)
      · exact ⟨(x,false),h,by simp [dot, zeroBit, e]⟩
      · exact ⟨(x,true),h,by simpa only [dot, Bool.and_true] using (flip _ _ _).mpr e⟩
    · rintro ⟨⟨x,a⟩,h,e⟩
      cases a with
      | false => exact Or.inl ⟨x,h,by simpa [dot, zeroBit] using e⟩
      | true =>
        right
        refine ⟨x,h,(flip _ _ _).mp ?_⟩
        simpa [dot] using e

theorem allForms (n : ℕ) (D : Word n → Bool → Prop) (x : Word n) :
    backward n D x ↔ ∀ u, D u (dot n u x) := by
  induction n with
  | zero =>
    change D () false ↔ ∀ u : Unit, D u false
    exact ⟨fun h u => by cases u; exact h, fun h => h ()⟩
  | succ n ih =>
    rw [backward]
    dsimp only
    rw [ih]
    constructor
    · rintro h ⟨u,a⟩
      cases a
      · simpa [dot, zeroBit] using (h u).1
      · simpa [dot] using (h u).2
    · intro h u
      exact ⟨by simpa [dot, zeroBit] using h (u,false),
             by simpa [dot] using h (u,true)⟩

def combine (n : ℕ) (S T : Word n → Prop) (u : Word n) (b : Bool) :=
  (forward n S u false ∧ forward n T u b) ∨
  (forward n S u true ∧ forward n T u (!b))

theorem pairForm (n : ℕ) (S T : Word n → Prop) (u : Word n) (b : Bool) :
    combine n S T u b ↔ ∃ x y, S x ∧ T y ∧ plus (dot n u x) (dot n u y) = b := by
  simp only [combine, anyForm]
  constructor
  · rintro (⟨⟨x,hx,e⟩,⟨y,hy,f⟩⟩ | ⟨⟨x,hx,e⟩,⟨y,hy,f⟩⟩)
    · exact ⟨x,y,hx,hy,by simp [e,f,plus]⟩
    · exact ⟨x,y,hx,hy,by simp [e,f,plus]⟩
  · rintro ⟨x,y,hx,hy,e⟩
    cases h : dot n u x with
    | false => exact Or.inl ⟨⟨x,hx,h⟩,⟨y,hy,by simpa [h,plus] using e⟩⟩
    | true =>
      right
      refine ⟨⟨x,hx,h⟩,⟨y,hy,?_⟩⟩
      rw [← e, h]
      simp [plus]

theorem circuitForms (n : ℕ) (S T : Word n → Prop) (z : Word n) :
    backward n (combine n S T) z ↔
    ∀ u, ∃ x y, S x ∧ T y ∧ plus (dot n u x) (dot n u y) = dot n u z := by
  simp only [allForms, pairForm]

/-- One gate per output pair (form, sign) in the forward step.
    One gate per pair (shorter form, sign) for each child in reverse. -/
def price : ℕ → ℕ
  | 0 => 0
  | n+1 => 2 * price n + 2 * 2^(n+1)

theorem priceExact (n : ℕ) : price n = 2*n*2^n := by
  induction n with
  | zero => simp [price]
  | succ n ih => rw [price,ih,pow_succ]; ring

#print axioms anyForm
#print axioms allForms
#print axioms pairForm
#print axioms circuitForms
#print axioms priceExact
end WidthReview
