import Square

/- The change of distance (11)–(12). -/
namespace Pack
noncomputable section

variable {I J : Type} {r p q a c : ℕ} {P Q X : I → J → ℝ}

theorem Width.squareSlice (h : Width (box X X) r) (hx : ∀ i j, 0 ≤ X i j) :
    Width X r := by
  by_cases hp : ∃ i j, 0 < X i j
  · obtain ⟨i, j, hij⟩ := hp
    have k := h.pull (fun u => (u, i)) (fun v => (v, j))
    convert k.scale (show 0 ≤ 1 / (X i j) by positivity) using 1
    funext u v
    dsimp only [box]
    field_simp
  · push_neg at hp
    exact ⟨Fin r, inferInstance, Fintype.card_fin r, fun _ _ => 0, fun _ _ => 0,
      by simp, by simp, fun i j => by simp [le_antisymm (hp i j) (hx i j)]⟩

theorem changedDistance {t e C : ℝ} (ht : 0 < t) (ht' : t ≤ 1)
    (he : 0 < e) (he' : e ≤ 1) (hc : 1 ≤ C) (hQ : ∀ i j, 1 ≤ Q i j)
    (l : Width P p) (k : Width Q q) (u : Width (fun i j => P i j - t * Q i j) a)
    (v : Width (fun i j => C - P i j) c)
    (w : Width (box (shift Q e) (shift Q e)) r) :
    let b := t^2*e^2/(2*C)
    0 < b ∧ b ≤ 1 ∧ Width (box (shift P b) (shift P b)) (3*r+a*(p+q)+2*c+1) := by
  have hc' : 0 < C := by linarith
  let b := t^2*e^2/(2*C)
  have hb : 0 < b ∧ b ≤ 1 := by
    have h := positiveShift (mul_pos ht he)
      (show t * e ≤ 1 by nlinarith) hc
    simpa only [mul_pow] using h
  refine ⟨hb.1, hb.2, ?_⟩
  have x := w.squareSlice (fun i j => sub_nonneg.mpr (he'.trans (hQ i j)))
  have one := Width.ones (I := I) (J := J)
  have h1 := (u.boxed l).add ((k.boxed u).scale ht.le)
  have h2 := (w.add (((x.boxed one).add (one.boxed x)).scale he.le)).scale (sq_nonneg t)
  have h3 := ((v.boxed one).add (one.boxed v)).scale hb.1.le
  have h4 := (Width.ones (I := I × I) (J := J × J)).scale (sq_nonneg b)
  have f := ((h1.add h2).add h3).add h4
  convert f using 1
  · funext i j
    dsimp only [box, shift, b]
    field_simp
    ring
  · ring

#print axioms Pack.Width.squareSlice
#print axioms Pack.changedDistance

end
end Pack
