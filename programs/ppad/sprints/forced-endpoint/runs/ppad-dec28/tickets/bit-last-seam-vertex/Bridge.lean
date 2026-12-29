import Mathlib.Data.Finset.Max

namespace SeamBridge

def top (W d : ℤ) := 3*W/2-d/2
def ray (W D d : ℤ) := 3*W/2+1+D/2-d
def base (W d y : ℤ) :=
  let r := min (W-d) (min y (2*W-y))
  min r (max (-r) (min (y-W+d/2) (2*W-y-d/2)))

def join (W D i z y : ℤ) := min (base W (D+z) y)
  (max (y-W+D/2+z-3) (2*i-W+D/2-2-y))

theorem room (W d y : ℤ) (_hw : 40 ≤ W) (he : W%2 = 0)
    (hd : 0 ≤ d ∧ 2*d ≤ W) (hy : W/2 ≤ y ∧ y ≤ top W d) :
    base W d y = y-W+d/2 := by
  unfold top at hy
  simp only [base]
  omega

theorem upper (W d y : ℤ) (_hw : 40 ≤ W) (he : W%2 = 0)
    (hd : 0 ≤ d ∧ 2*d ≤ W) (hy : top W d ≤ y ∧ y ≤ 2*W-d/2) :
    base W d y = 2*W-y-d/2 := by
  unfold top at hy
  simp only [base]
  omega

theorem start (W D i y : ℤ) (_hw : 40 ≤ W) (he : W%2 = 0)
    (hd : 0 ≤ D ∧ 2*D ≤ W) (hi : W/2+1 ≤ i ∧ i ≤ top W D-2)
    (hy : 0 ≤ y ∧ y ≤ 2*W) :
    join W D i 0 y = base W D y -
      (if y < i then 0 else if y = i then 2 else if y ≤ top W D then 3
       else if y = top W D+1 then 1 else 0) := by
  unfold join
  rw [Int.add_zero D]
  split_ifs with a b c e
  · unfold top at hi
    simp only [base]
    omega
  · rw [room W D y _hw he hd (by omega)]
    omega
  · rw [room W D y _hw he hd (by omega)]
    omega
  · unfold top at e c hi
    rw [upper W D y _hw he hd (by unfold top; omega)]
    omega
  · unfold top at e c hi
    simp only [base]
    omega

theorem clear (W D i y : ℤ) (_hw : 40 ≤ W) (he : W%2 = 0)
    (hd : 0 ≤ D ∧ 2*(D+6) ≤ W) (hi : W/2+1 ≤ i)
    (hy : 0 ≤ y ∧ y ≤ 2*W) :
    join W D i 6 y = base W (D+6) y := by
  simp only [join, base]
  omega

theorem noHit (W D E i z : ℤ) (_hw : 40 ≤ W) (he : W%2 = 0)
    (hd : 0 ≤ D ∧ D+6 ≤ E ∧ 2*E ≤ W) (hz : 0 ≤ z ∧ z < 6) :
    join W D i z (ray W E (D+z)) = base W (D+z) (ray W E (D+z)) := by
  simp only [join, base, ray]
  omega

def signed (a b c : ℤ) : ℤ :=
  if a%3 = b%3 ∨ b%3 = c%3 ∨ a%3 = c%3 then 0 else
    if (b-a)%3 = 1 then 1 else -1

-- Only the upper triangle can see the changed site in the lower cell.
theorem returning (s : ℤ) (hs : s = 1 ∨ s = 2) :
    signed s 0 1 = s-1 ∧ signed 0 s (-1) = 2-s ∧
    signed (-1) (-1) s = 0 := by
  rcases hs with rfl|rfl <;> decide

-- A step with one moving lower wall always retains all translated points.
-- With a fixed wall, there is an extra point at the old minimum.
theorem advance (S F : Finset ℤ) (l h : ℤ) (hs : S.Nonempty)
    (hl : ∀ x ∈ S, l ≤ x) (hh : h = 0 ∨ h = 1) :
    S.card + 1 ≤ (((S ∪ S.image (fun x => x+1)).filter
      (fun x => l+h ≤ x)) \ F).card + F.card + h.toNat := by
  let T := (S ∪ S.image (fun x => x+1)).filter (fun x => l+h ≤ x)
  have incl : T ⊆ (T \ F) ∪ F := by
    intro x hx
    by_cases u : x ∈ F
    · exact Finset.mem_union_right _ u
    · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hx,u⟩)
  have ub := (Finset.card_le_card incl).trans (Finset.card_union_le _ _)
  have sub : S.image (fun x => x+1) ⊆ T := by
    intro y hy
    refine Finset.mem_filter.mpr ⟨Finset.mem_union_right S hy, ?_⟩
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
    have := hl x hx
    omega
  have eq : (S.image (fun x => x+1)).card = S.card :=
    Finset.card_image_of_injective S (by intro a b h; dsimp at h; omega)
  rcases hh with hz|hz
  · let m := S.min' hs
    have hm : m ∈ S := S.min'_mem hs
    have fresh : m ∉ S.image (fun x => x+1) := by
      intro h
      obtain ⟨x,hx,hxe⟩ := Finset.mem_image.mp h
      have : m ≤ x := Finset.min'_le S _ hx
      omega
    have inc : insert m (S.image (fun x => x+1)) ⊆ T := by
      intro y hy
      rcases Finset.mem_insert.mp hy with rfl|u
      · exact Finset.mem_filter.mpr ⟨Finset.mem_union_left _ hm, by
          have := hl m hm
          omega⟩
      · exact sub u
    have e := Finset.card_le_card inc
    rw [Finset.card_insert_of_not_mem fresh, eq] at e
    exact e.trans (ub.trans (Nat.le_add_right _ _))
  · have e := Finset.card_le_card sub
    rw [eq] at e
    exact Nat.add_le_add (e.trans ub) (by omega)

#print axioms room
#print axioms upper
#print axioms start
#print axioms clear
#print axioms noHit
#print axioms returning
#print axioms advance

end SeamBridge
