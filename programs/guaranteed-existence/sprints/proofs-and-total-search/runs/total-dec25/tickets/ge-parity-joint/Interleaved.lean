import Differences
import Causal

/-! Use the complete cell at every step. A nonzero point can change
between queries. The underlying signed sum stays the same. -/
namespace Joint
open Residual Extra GroupsBound Finset
open scoped Classical
variable {t n r d k : ℕ} {w : Tag t} {Z : List (Tag t)} {S : Group t} {x : Input t}
variable {I : Type} {g : I → Input t → ℤ}

theorem restrict {a : Input t} {W : List (Tag t)} {T : Group t}
    (limited : Limited w Z S x d g)
    (sub : ∀ b, Fixed w W T a b → Fixed w Z S x b) : Limited w W T a d g := by
  intro l
  obtain ⟨U,size,seen⟩ := limited l
  exact ⟨U,size,fun y z hy hz => seen y z (sub _ hy) (sub _ hz)⟩

variable [Fintype I]

theorem more (empty : EmptyHull w Z x) (z : Tag t) (lim : Limited w Z S x d g)
    (nz : (∑ l, g l x) ≠ 0) (room : k + d + S.card + Z.length + 1 ≤ t)
    (small : 2^Z.length * 3^k < 4^k) :
    ∃ y, Fixed w Z S x y ∧ (∑ l, g l y) ≠ 0 ∧ EmptyHull w (z::Z) y := by
  let C := hull w (z::Z) \ hull w Z
  have sub : C ⊆ (hull w Z).image (flipTag w z) := by
    intro u h
    obtain ⟨a,b⟩ := mem_sdiff.mp h
    rw [hull] at a
    exact (mem_union.mp a).resolve_left b
  have le : C.card ≤ 2^Z.length :=
    (card_le_card sub).trans (card_image_le.trans (card_hull w Z))
  obtain ⟨y,h,hn,hy⟩ := signed_avoid C (fun _ ha => (mem_sdiff.mp ha).2) g lim nz room
    (lt_of_le_of_lt (Nat.mul_le_mul_right _ le) small)
  refine ⟨y,h,hn,?_⟩
  intro u hu
  by_cases old : u ∈ hull w Z
  · have bad := empty u old
    unfold Valid at bad ⊢
    rw [← h.1.hull_eq old]
    exact bad
  exact fun hv => hy u (mem_sdiff.mpr ⟨hu,old⟩) (fun i _ => hv i)

inductive Mixed (t : ℕ) : ℕ → ℕ → Type
  | leaf (answer : Tag t) : Mixed t 0 0
  | ask {n r : ℕ} (z : Tag t) (branch : (Fin t → Q) → Mixed t n r) : Mixed t (n+1) r
  | probe {n r : ℕ} (i : Fin t) (branch : (Fin t → Fin 3 → Q) → Mixed t n r) :
      Mixed t n (r+1)

def evaluate : {n r : ℕ} → Mixed t n r → Input t → Tag t
  | _, _, .leaf u, _ => u
  | _, _, .ask z branch, y => evaluate (branch (readAt y z)) y
  | _, _, .probe i branch, y => evaluate (branch (y.2 i)) y

theorem adversary (tree : Mixed t n r) (empty : EmptyHull w Z x)
    (lim : Limited w Z S x d g) (nz : (∑ l, g l x) ≠ 0)
    (two : 2 ≤ k) (room : k + d + S.card + Z.length + n + r ≤ t)
    (small : 2^(Z.length+n-1) * 3^k < 4^k) :
    ∃ y, Fixed w Z S x y ∧ (∑ l, g l y) ≠ 0 ∧ ¬ Valid y (evaluate tree y) := by
  induction tree generalizing x Z S with
  | leaf u =>
    by_cases old : u ∈ hull w Z
    · exact ⟨x,self_fixed ..,nz,empty u old⟩
    have out : ∀ v ∈ ({u} : Finset (Tag t)), v ∉ hull w Z := by simpa using old
    obtain ⟨y,h,ne,bad⟩ := signed_avoid (k := 1) {u} out g lim nz (by omega) (by simp)
    exact ⟨y,h,ne,fun hv => bad u (mem_singleton_self u) (fun i _ => hv i)⟩
  | @ask n r z branch ih =>
    have le : 2^Z.length ≤ (2:ℕ)^(Z.length+(n+1)-1) :=
      Nat.pow_le_pow_right (by decide) (by omega)
    obtain ⟨y,hy,ne,bad⟩ := more (k := k) empty z lim nz (by omega)
      (lt_of_le_of_lt (Nat.mul_le_mul_right _ le) small)
    have len : (z::Z).length+n = Z.length+(n+1) := by simp; omega
    have sub (a : Input t) (h : Fixed w (z::Z) S y a) : Fixed w Z S x a :=
      hy.trans ⟨h.1.tail,h.2⟩
    obtain ⟨p,hp,nn,fail⟩ := ih (readAt y z) bad (restrict lim sub) ne (by omega)
      (by rw [len]; exact small)
    refine ⟨p,sub p hp,nn,?_⟩
    rw [evaluate,← hp.1.head]
    exact fail
  | @probe n r i branch ih =>
    have sub (a : Input t) (h : Fixed w Z (insert i S) x a) : Fixed w Z S x a :=
      ⟨h.1,fun j hj => h.2 j (mem_insert_of_mem hj)⟩
    obtain ⟨y,h,ne,fail⟩ := ih (x.2 i) empty (restrict lim sub) nz
      (by have := card_insert_le i S; omega) small
    refine ⟨y,sub y h,ne,?_⟩
    rw [evaluate,← h.2 i (mem_insert_self ..)]
    exact fail

theorem mixed_bound (tree : Mixed t n r) (len : Z.length = 2) (empty : EmptyHull w Z x)
    (lim : Limited w Z ∅ x d g) (nz : (∑ l, g l x) ≠ 0)
    (correct : ∀ y, Same w Z x y → (∑ l, g l y) ≠ 0 → Valid y (evaluate tree y)) :
    4^(t-d-r-n-2) ≤ 2^(n+1) * 3^(t-d-r-n-2) := by
  by_contra! small
  let k := t-d-r-n-2
  have two : 2 ≤ k := by
    have le : 2 ≤ (2:ℕ)^(n+1) := by
      have h : (2:ℕ)^1 ≤ 2^(n+1) := Nat.pow_le_pow_right (by decide) (by omega)
      exact h
    change 2^(n+1)*3^k < 4^k at small
    by_cases kl : 2 ≤ k
    · exact kl
    have alt : k = 0 ∨ k = 1 := by omega
    rcases alt with e | e
    · rw [e,pow_zero,pow_zero,mul_one] at small; omega
    · rw [e,pow_one,pow_one] at small; omega
  have room : k + d + (∅ : Group t).card + Z.length + n + r ≤ t := by
    rw [card_empty]; unfold k at *; omega
  have size : Z.length+n-1 = n+1 := by omega
  obtain ⟨y,h,ne,bad⟩ := adversary tree empty lim nz two room (by rw [size]; exact small)
  exact bad (correct y h.1 ne)

#print axioms Joint.mixed_bound
end Joint
