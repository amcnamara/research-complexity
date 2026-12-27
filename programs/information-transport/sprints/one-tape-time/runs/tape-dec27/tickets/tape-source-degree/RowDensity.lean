import Volumes

/-!
Adaptive partitions with a rank budget on *rows*. The paint, offset,
serialization and full tape splicing are from Khanukov v1.0.1.
-/
namespace DegreeVolume
open Adaptive Finset
open scoped Classical
noncomputable section
variable {Q S : Type} [Fintype Q] [Fintype S] {M : Machine Q}
    {N n L P R b h δ u D : ℕ} {A : Finset (Word N)} {X : S → Word N}

def density (X : S → Word N) (D n P R : ℕ) :=
  ∀ J : Finset (Fin N), (rows n J).card ≤ P →
    ∃ I ⊆ J, R*J.card ≤ P*I.card ∧ Marginal X D I

theorem forFast (width : Width Q (L+N) N b (3*n)) (hn : 0 < n)
    (hb : 0 < b) (hu : 0 < u) (limit : 2*u ≤ P*n) (cap : R ≤ P)
    (speed : ∀ s, fast M L (X s)) (sound : ∀ y, accepts M y → y ∈ A)
    (sp : density X D n P R) (cat : A.card ≤ 2^h)
    (gap : P*(h+loss (L+N) N b u (3*n) δ) < R*N) :
    Fintype.card S * 2^δ ≤ D := by
  choose path hp using fun s => padded (speed s)
  choose off ok using fun s => offset hb (hp s).1
  let colors := fun s => paint (L+N) N u (off s) (path s)
  let f := fun (z : Color (L+N) N) s => (cost (3*n) u (off s) (path s) z,
    serial u (off s) (X s) (path s) z)
  apply fractionTail (c := colors) hp (fun y _ r => sound y (original r.1)) f
    _ _ _ _ (fun s => total_cost (hp s) hu (ok s)) cap cat gap
  · exact fun z s low => sp _ (cheapRows (hp s) (off s) z hn le_rfl hu limit low)
  · exact fun z _ => serial_bound width z
  · exact fun _ s t eq => serial_sound (hp s).1 (hp t).1 (congrArg Prod.snd eq.symm)
  · simp only [Color,Region,Fintype.card_prod,Fintype.card_fin,pow_add]
    apply Nat.mul_le_mul_right
    have count := Nat.mul_le_mul (Nat.mul_le_mul width.time width.input)
      (le_trans (Nat.le_succ N) width.input)
    apply count.trans
    simp only [← pow_add]
    exact le_of_eq (by congr 1; omega)

theorem rowFraction (width : Width Q (L+N) N b (3*n)) (hn : 0 < n)
    (hb : 0 < b) (hu : 0 < u) (limit : 2*u ≤ P*n) (cap : R ≤ P)
    (sound : ∀ y, accepts M y → y ∈ A)
    (sp : density X (Fintype.card S) n P R) (cat : A.card ≤ 2^h)
    (gap : P*(h+loss (L+N) N b u (3*n) δ) < R*N) :
    #{s | fast M L (X s)} * 2^δ ≤ Fintype.card S := by
  let F := univ.filter fun s => fast M L (X s)
  let Y := fun s : ↥F => X s.val
  have thin : density Y (Fintype.card S) n P R := by
    intro J hj
    obtain ⟨I,hI,rate,flat⟩ := sp J hj
    refine ⟨I,hI,rate,fun v => ?_⟩
    apply le_trans _ (flat v)
    apply Nat.mul_le_mul_right
    apply card_le_card_of_injOn Subtype.val
    · exact fun s hs => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hs).2⟩
    exact fun _ _ _ _ e => Subtype.ext e
  have conclusion := forFast width hn hb hu limit cap
    (fun s : ↥F => (mem_filter.mp s.property).2) sound thin cat gap
  rwa [Fintype.card_coe] at conclusion

end
end DegreeVolume
#print axioms DegreeVolume.forFast
#print axioms DegreeVolume.rowFraction

/-
For the proof adaptations in Volumes and RowDensity from Counting.lean
and RowTail.lean in the release named above.

MIT License

Copyright (c) 2026 Dmitry Khanukov

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN
NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE
USE OR OTHER DEALINGS IN THE SOFTWARE.
-/
