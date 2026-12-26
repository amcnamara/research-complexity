import Std

/-!
One positive correction and the vote count for a single NOT.
The witness proof uses a padded data word; the specified function can ignore
some coordinates. The counting proof is independent of the choice of encoding.
-/
namespace Internal

abbrev Word (ι : Type) := ι → Bool
variable {ι : Type}

def eventB (a b : Bool) (ge : Word ι → Word ι → Prop) (lo hi : Word ι) : Prop :=
  (a = true ∧ b = true) ∨ (a = true ∧ ge lo hi) ∨
    (b = true ∧ ∃ i, lo i = true ∧ hi i = true)

def verify (b : Bool) (p : Word ι → Word ι → Prop) (lo hi x : Word ι) : Prop :=
  b = true ∧ (∀ i, lo i = true ∨ hi i = true) ∧ p lo hi ∧
    (∀ i, lo i = true ∨ x i = true)

/-- The positive tests on a paired word certify F exactly by existence
outside B. The test ge and the off-code behavior of p are unrestricted. -/
theorem witness (f : Word ι → Prop) (p ge : Word ι → Word ι → Prop)
    (inc : ∀ y x, (∀ i, y i = true → x i = true) → f y → f x)
    (dual : ∀ lo hi, (∀ i, lo i = !(hi i)) → (p lo hi ↔ f hi))
    (x : Word ι) :
    f x ↔ ∃ a b lo hi, ¬eventB a b ge lo hi ∧ verify b p lo hi x := by
  constructor
  · intro yes
    refine ⟨false, true, fun i => !(x i), x, ?_, rfl, ?_, ?_, ?_⟩
    · rintro (⟨bad,_⟩ | ⟨bad,_⟩ | ⟨_,i,h0,h1⟩)
      · contradiction
      · contradiction
      · simp [h1] at h0
    · intro i; cases val : x i <;> simp [val]
    · exact (dual _ _ (fun _ => rfl)).mpr yes
    · intro i; cases val : x i <;> simp [val]
  · rintro ⟨a,b,lo,hi,out,hb,full,pass,below⟩
    have honest (i : ι) : lo i = !(hi i) := by
      have both : ¬(lo i = true ∧ hi i = true) :=
        fun h => out (Or.inr (Or.inr ⟨hb,i,h⟩))
      have some := full i
      cases e0 : lo i <;> cases e1 : hi i <;> simp_all
    apply inc hi x _ ((dual lo hi honest).mp pass)
    intro i h
    have pair := below i
    simpa [honest i, h] using pair

/-- Numerical consequences of the block cardinalities in (3).
Here M is the number of low words. -/
theorem balance (m : Nat) (many : 4 ≤ m) :
    let M := 4^m
    let D := 3^m
    let L := (4*M-1)/3
    let R := (M+2)/3-D
    let S := (2*M+1)/3
    R ≤ S ∧ S ≤ M ∧ 3*M-D-R = 2*L ∧ 2*M-S = L ∧ 4*M = 3*L+1 := by
  have rem : 4^m % 3 = 1 := by
    clear many
    induction m with
    | zero => decide
    | succ i ih => rw [Nat.pow_succ]; omega
  have bound : 3*3^m ≤ 4^m := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le many
    clear rem many
    induction j with
    | zero => decide
    | succ j ih =>
      rw [← Nat.add_assoc, Nat.pow_succ, Nat.pow_succ]
      omega
  dsimp
  omega

structure Row where
  u : Bool
  b : Bool
  w : Bool
  nested : u = true → b = true

def gates (t : Nat) (z : Row) : Bool × Bool × Bool :=
  let a := decide (5 ≤ t) || (decide (1 ≤ t) && (z.b || z.w))
  let g := decide (6 ≤ t) || (decide (4 ≤ t) && z.b) || (decide (2 ≤ t) && z.u)
  let c := decide (7 ≤ t) || (decide (3 ≤ t) && z.u)
  (a,g,c)

def emit (t : Nat) (z : Row) : Bool :=
  let (a,g,c) := gates t z
  c || (a && !g)

def extra (z : Row) := !z.b && z.w

def count (p : Row → Bool) : List Row → Nat
  | [] => 0
  | z :: zs => (p z).toNat + count p zs

/-- Which column has how many ones, as an additive identity.
Rows may repeat. In the formal table extra witnesses persist also in
columns two and four. Only the actual column is subject to (1). -/
theorem column (rows : List Row) :
    let u := count Row.u rows
    let b := count Row.b rows
    let w := count extra rows
    let y := fun j => count (emit j) rows
    y 0 = 0 ∧ y 1 = b+w ∧ y 2 + u = b+w ∧ y 3 = b+w ∧ y 4 = u+w ∧
    y 5 + b = rows.length + u ∧ y 6 = u ∧ y 7 = rows.length := by
  induction rows with
  | nil => simp [count]
  | cons z zs ih =>
    dsimp at ih
    rcases z with ⟨u,b,w,nested⟩
    cases u <;> cases b <;> cases w <;>
      simp [count, emit, gates, extra] at nested ⊢ <;> omega

/-- (1) is used only for the zero versus nonzero count. -/
theorem twoThirds (rows : List Row) (L t : Nat) (small : t ≤ 7)
    (length : rows.length = 3*L+1) (sizeU : count Row.u rows = L)
    (sizeB : count Row.b rows = 2*L)
    (sound : count extra rows = 0 ↔ t % 2 = 0) :
    let ones := count (emit t) rows
    let correct := if t % 2 = 0 then rows.length - ones else ones
    3*correct ≥ 2*rows.length := by
  have cols := column rows
  dsimp at cols
  have cases8 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 ∨ t = 5 ∨ t = 6 ∨ t = 7 := by
    omega
  rcases cases8 with h|h|h|h|h|h|h|h <;> subst t <;> dsimp <;> omega

#print axioms witness
#print axioms balance
#print axioms column
#print axioms twoThirds
end Internal
