import Window
import Read

/- A row is the position of a distinct attained key in the full list.
   Missing codes have no position. A listing supplies one representative
   per row retained when the free input ranges over the indicated block. -/
namespace ThreeSplit
open FaceWindow

-- With equal substituted NOT outputs, every next entering wire and
-- also the final wire are positive functions of the raw input. The
-- key is nondecreasing even if trailing portions cease to agree.
theorem keyMono (a b : RunRead.Source) (q : Nat)
    (same : ∀ xs, xs.length ≤ q → a xs = true → b xs = true)
    (n : Nat) (xs : List Bool) (room : xs.length+n = q) :
    RunRead.pair a n xs ≤ RunRead.pair b n xs := by
  induction n generalizing xs with
  | zero =>
    have h := same xs (by omega)
    cases u : a xs <;> cases v : b xs <;> simp [RunRead.pair,u,v] at h ⊢
  | succ n ih =>
    have h := same xs (by omega)
    have first := ih (true :: xs) (by simp; omega)
    have second := ih (false :: xs) (by simp; omega)
    have lt := RunRead.small a n (true :: xs)
    cases u : a xs <;> cases v : b xs <;>
      simp [RunRead.pair,u,v] at h ⊢ <;> omega

variable {X G Y E : Type}

structure Listing (key : E → Nat) where
  last : Nat
  rep : Nat → E
  ordered : ∀ i, i < last → key (rep i) < key (rep (i+1))
  cover : ∀ x, ∃ i, i ≤ last ∧ key (rep i) = key x

namespace Listing
variable {key : E → Nat} (L : Listing key) (f : Nat → Bool)

def count := drops (f ∘ (key ∘ L.rep)) L.last

theorem pair : L.count f = 0 ∨
    ∃ a b, f (key a) = true ∧ f (key b) = false ∧
      drops f (key a) + L.count f ≤ drops f (key b) := by
  rcases ends f (key ∘ L.rep) L.last (fun i h => Nat.le_of_lt (L.ordered i h)) with
    zero|⟨i,j,_,_,yes,no,gap,_⟩
  · exact Or.inl zero
  · exact Or.inr ⟨L.rep i,L.rep j,yes,no,gap⟩

theorem budget (a b : Nat) (ab : a ≤ b)
    (lo : ∀ x, a ≤ drops f (key x)) (hi : ∀ x, drops f (key x) ≤ b) :
    a + L.count f ≤ b := by
  rcases L.pair f with h|⟨x,y,_,_,gap⟩
  · omega
  · have := lo x
    have := hi y
    omega

end Listing

def maj (u v w : Bool) := (u && v) || ((u || v) && w)

-- The only input-order assumptions needed about the original row map
-- are left bottom and right top. Every restriction uses this same map.
structure Cube (X G Y : Type) where
  x : X → Bool
  g : G → Bool
  y : Y → Bool
  x₀ : X
  x₁ : X
  g₀ : G
  y₁ : Y
  xLo : x x₀ = false
  xHi : x x₁ = true
  gLo : g g₀ = false
  yHi : y y₁ = true
  f : Nat → Bool
  last : Nat
  row : X → G → Y → Nat
  answer : ∀ a b c, f (row a b c) = maj (x a) (g b) (y c)
  valid : ∀ a b c, row a b c ≤ last
  left : ∀ a b c, row x₀ b c ≤ row a b c
  right : ∀ a b c, row a b c ≤ row a b y₁

namespace Cube
variable (C : Cube X G Y)
def D := drops C.f C.last
def R (a : X) (b : G) (c : Y) := drops C.f (C.row a b c)

theorem cap (a b c) : C.R a b c ≤ C.D := (advance C.f (C.valid a b c)).1

theorem rightBudget (a b) (ly : Listing (C.row a b)) :
    ly.count C.f ≤ C.R a b C.y₁ := by
  have h := ly.budget C.f 0 (C.R a b C.y₁) (Nat.zero_le _)
    (fun _ => Nat.zero_le _) (fun c => (advance C.f (C.right a b c)).1)
  simpa using h

theorem leftBudget (b) (lx : Listing (fun a => C.row a b C.y₁)) :
    C.R C.x₀ b C.y₁ + lx.count C.f ≤ C.D :=
  lx.budget C.f _ _ (C.cap C.x₀ b C.y₁)
    (fun a => (advance C.f (C.left a b C.y₁)).1) (fun a => C.cap a b C.y₁)

-- b fixes G for the left face, (a,u) fix X,G for the right face.
-- The G face is prescribed. The conclusion witnesses actual restrictions.
theorem split (lg : Listing (fun b => C.row C.x₀ b C.y₁))
    (lx : ∀ b, Listing (fun a => C.row a b C.y₁))
    (ly : ∀ a b, Listing (C.row a b)) :
    ∃ b a u, C.g b = false ∧ C.x a ≠ C.g u ∧
      (lx b).count C.f + lg.count C.f + (ly a u).count C.f ≤ C.D := by
  rcases lg.pair C.f with none|⟨u,b,yes,no,gap⟩
  · rcases (lx C.g₀).pair C.f with empty|⟨a,z,yes,_,gap⟩
    · refine ⟨C.g₀,C.x₁,C.g₀,C.gLo,by simp [C.xHi,C.gLo],?_⟩
      have := C.rightBudget C.x₁ C.g₀ (ly C.x₁ C.g₀)
      have := C.cap C.x₁ C.g₀ C.y₁
      omega
    · simp [C.answer,maj,C.gLo,C.yHi] at yes
      refine ⟨C.g₀,a,C.g₀,C.gLo,by simp [yes,C.gLo],?_⟩
      change C.R a C.g₀ C.y₁ + _ ≤ C.R z C.g₀ C.y₁ at gap
      have := C.rightBudget a C.g₀ (ly a C.g₀)
      have := C.cap z C.g₀ C.y₁
      omega
  · simp [C.answer,maj,C.xLo,C.yHi] at yes no
    refine ⟨b,C.x₀,u,no,by simp [C.xLo,yes],?_⟩
    change C.R C.x₀ u C.y₁ + _ ≤ C.R C.x₀ b C.y₁ at gap
    have := C.rightBudget C.x₀ u (ly C.x₀ u)
    have := C.leftBudget b (lx b)
    omega

theorem expose (lg : Listing (fun b => C.row C.x₀ b C.y₁))
    (lx : ∀ b, Listing (fun a => C.row a b C.y₁))
    (ly : ∀ a b, Listing (C.row a b)) :
    ∃ b a u, (∀ s, C.f (C.row s b C.y₁) = C.x s) ∧
      (∀ t, C.f (C.row C.x₀ t C.y₁) = C.g t) ∧
      (∀ v, C.f (C.row a u v) = C.y v) ∧
      (lx b).count C.f + lg.count C.f + (ly a u).count C.f ≤ C.D := by
  obtain ⟨b,a,u,no,ne,paid⟩ := C.split lg lx ly
  refine ⟨b,a,u,?_,?_,?_,paid⟩
  · simp [C.answer,maj,no,C.yHi]
  · simp [C.answer,maj,C.xLo,C.yHi]
  · cases h : C.x a <;> cases k : C.g u <;> simp [C.answer,maj,h,k] at ne ⊢

#print axioms keyMono
#print axioms Listing.pair
#print axioms split
#print axioms expose
end Cube
end ThreeSplit
